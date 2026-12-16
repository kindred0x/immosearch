"""Recherche locale par commune et pagination départementale."""
import json
import re
import time
from pathlib import Path
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor

from bs4 import BeautifulSoup
from app import slug, number, fetch
from reseaux import text, listing

ROOT = Path(__file__).parent
COMMUNES = json.loads((ROOT / 'communes.json').read_text())
TOWNS = {slug(n): (n,d) for d,n,_ in COMMUNES}
SITES = {'alt':'Alentoor','lsi':'Le Site Immo','si':'Superimmo'}
BASE = {'alt':'https://www.alentoor.fr','lsi':'https://www.lesiteimmo.com','si':'https://www.superimmo.com'}
DEPTS = ['rhone-alpes/drome','provence-alpes-cote-d-azur/vaucluse','rhone-alpes/ardeche']


def searches(name, postcode):
    town=slug(name)
    return {
        'alt':f"{BASE['alt']}/{town}/immobilier/location/maison",
        'lsi':f"{BASE['lsi']}/louer/maison/{town}-{postcode}",
    }


def image(card,source):
    el=card.select_one('img[alt*="Maison"][src]') if source=='si' else card.select_one('img[src]')
    if not el or 'placeholder' in el['src']:
        return ''
    return urljoin(BASE[source],el['src'])


def parse(doc,source):
    selector={'alt':'.item-realestate', 'lsi':'article', 'si':'article'}[source]
    structured={}
    script=doc.select_one('script[data-hid="listing-collection"]')
    if source=='lsi' and script:
        try:
            for entry in json.loads(script.string)['mainEntity']['itemListElement']:
                item=entry['item']
                structured[item['url']]=item
        except (ValueError,TypeError,KeyError):
            pass
    for card in doc.select(selector):
        if source=='alt':
            a=card.select_one('.item-title a[href^="/"]')
            if not a: continue
            town=a['href'].split('/')[1]
            price=text(card.select_one('.item-price'))
            if '/ mois' not in price: continue
            content=text(card.select_one('.col-item-content'))
            desc=text(card.select_one('.item-text'))
            info=text(a)
        elif source=='lsi':
            a=next((x for x in card.select('a[href^="/louer/"]') if '€' in text(x)),None)
            if not a: continue
            town=re.sub(r'-\d{5}$','',a['href'].split('/')[-2])
            info=content=desc=text(a)
            item=structured.get(urljoin(BASE[source],a['href']),{})
            price=text(a.select_one('.property-price'))
            desc=item.get('description') or content
            content=desc
            if 'OutOfStock' in str(item.get('offers',{}).get('availability','')):continue
        else:
            links=card.select('a[href^="/annonces/location-"]')
            a=next((x for x in links if '€' in text(x)),None)
            if not a: continue
            m=re.search(r'-\d+m-([\w-]+?)-\d{5}-',a['href'])
            if not m: continue
            town=m[1]
            info=text(a)
            price=info.split('€')[0]
            content=desc=text(links[-1])
        if town not in TOWNS: continue
        if re.search(r'accession|devenez propri[eé]taire|devenir propri[eé]taire|location saisonnière|location de vacances|par semaine|chambre (?:à louer|chez)|colocation uniquement|projet de construction',content,re.I):
            continue
        area=re.findall(r'([\d.,]+)\s*m²',info)
        rooms=re.search(r'(\d+) pièces?',info)
        if not area or not number(price): continue
        name,dist=TOWNS[town]
        x=listing(urljoin(BASE[source],a['href']),name,price,area[0],rooms[1] if rooms else None,image(card,source))
        if x['price'] and x['area']:
            yield dict(x,distance=dist,source=SITES[source],description=desc[:2400])


def scan(source,cache=None):
    seen,errors,checked={},[],[]
    failures=0
    def read(url,index):
        nonlocal failures
        file=cache/(source+str(index)) if cache else None
        if file and file.exists():
            data=file.read_bytes()
        elif cache or failures>=4:
            errors.append(url)
            return None
        else:
            time.sleep(.8)
            try:
                data=fetch(url,int(time.time()//3600))
            except Exception:
                failures+=1
                errors.append(url)
                return None
        failures=0
        doc=BeautifulSoup(data,'html.parser')
        if not re.search(r'locat|louer',text(doc.h1),re.I) or 'maison' not in text(doc.h1).lower():
            errors.append(url)
            return None
        for item in parse(doc,source):
            seen[item['url']]=item
        return doc
    if source=='si':
        for i,dept in enumerate(DEPTS):
            base=BASE[source]+'/location/maison/'+dept
            for page in range(1,51):
                doc=read(base+('/p/'+str(page) if page>1 else ''),i+3*(page-1))
                if not doc or not doc.select_one(f'a[href$="/p/{page+1}"]'):break
    else:
        for i,dept in enumerate(['drome-26','vaucluse-84','ardeche-07']):
            label,code=dept.split('-')
            url=(BASE[source]+f'/{code}-{label}/immobilier/location/maison' if source=='alt'
                 else BASE[source]+'/louer/maison/'+dept)
            read(url,'dept'+str(i))
        for i,(_,name,codes) in enumerate(COMMUNES):
            url=searches(name,codes[0])[source]
            doc=read(url,i)
            if doc and re.sub(r'^(le|la|les)-','',slug(name)) in slug(text(doc.h1)):
                checked.append(name)
            elif doc:
                errors.append(url)
    return dict(source=SITES[source],items=list(seen.values()),errors=errors,checked=checked)


def collect_local(cache=None):
    with ThreadPoolExecutor(3) as pool:
        return list(pool.map(lambda s:scan(s,cache),SITES))
