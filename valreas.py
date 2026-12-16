"""Actualise les locations dans les communes proches de Valréas."""
import json
import re
import time
from datetime import datetime
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup
import reseaux
from alentours import collect_local
from app import slug, number, parse_pv, fetch, PV

ROOT = Path(__file__).parent
TOWNS = {slug(n): (n, d) for d,n,_ in json.loads((ROOT/'communes.json').read_text())}
C21 = 'https://www.century21.fr'
LS = 'https://www.locservice.fr'
DEPTS = ['vaucluse-84', 'drome-26', 'ardeche-07']


def clean(node):
    return ' '.join(node.get_text(' ', strip=True).split()) if node else ''


def pv(doc):
    for x in parse_pv(doc):
        if re.search('maison|villa|mas |pavillon|ferme|bastide', x['kind'], re.I):
            yield x


def century(doc):
    for card in doc.select('.c-the-property-thumbnail-with-content'):
        text = clean(card)
        m = re.search(r'([A-ZÀ-Ü -]+?)\s+(?:26|84|07)\s+([\d,]+) m\s*2\s*,\s*(\d+) pièce', text)
        price = re.search(r'louer ([\d ]+) €', text)
        a = card.select_one('a[href^="/trouver_logement/detail/"]')
        if m and price and a:
            yield dict(place=m[1].strip(), area=number(m[2]), rooms=int(m[3]),
                       price=int(price[1].replace(' ','')), image='',kind='Maison',url=C21+a['href'])


def locservice(doc):
    for card in doc.select('.accommodation-ad article'):
        a = card.select_one('h3 a')
        info = [clean(i) for i in card.select('.accommodation-ad-characteristic')]
        if len(info)<3 or not a or not a['href'].startswith(LS+'/') or 'Loué' in clean(card):
            continue
        img=card.select_one('img')
        yield dict(place=info[0],area=number(info[1]),rooms=number(clean(a)),
                   price=number(info[2].replace(' ','')), image=img.get('src','') if img else '',
                   url=a['href'],kind='Maison')


def collect(source, urls, parser, selector):
    items, errors, seen = [], [], set()
    def read(url):
        time.sleep(.6)
        try:
            return BeautifulSoup(fetch(url,int(time.time()//3600)), 'html.parser')
        except Exception:
            errors.append(url)
            return BeautifulSoup('', 'html.parser')
    for start in urls:
        url = start
        for page in range(1,11):
            doc=read(url)
            for x in parser(doc):
                if x['url'] in seen:
                    continue
                seen.add(x['url'])
                detail=None
                if source=='Nestenn':
                    detail=read(x['url'])
                    address=next((clean(a) for a in detail.select('.titre3') if re.match(r'^\d{5} ',clean(a))), '')
                    x['place']=address[6:]
                town=TOWNS.get(slug(x['place'].split('(')[0]))
                if not town or not x['price']:
                    continue
                x['place'],x['distance']=town
                detail=detail or read(x['url'])
                desc=' '.join(clean(el) for el in detail.select(selector))
                if source=='FNAIM' and not desc:
                    continue
                if re.search(r'chambre à louer dans|résidence réservée aux seniors|je recherche une maison|nous recherchons une maison|résidence les senioriales',desc,re.I):
                    continue
                photo=detail.select_one('meta[property="og:image"]')
                if photo and not x['image']:
                    x['image']=photo.get('content','')
                items.append(dict(x,source=source,description=desc[:2600]))
            if source=='FNAIM':
                next_link=doc.select_one(f'a[href*="-page-{page+1}.htm"]')
                if not next_link or not next_link['href'].startswith('/liste-annonces-immobilieres/'):
                    break
                url=reseaux.FNAIM+next_link['href']
                continue
            if source!='ParuVendu' or not doc.select_one(f'a[href$="?p={page+1}"]'):
                break
            url=start+f'?p={page+1}'
    print(source,len(items),'erreurs',len(errors),flush=True)
    return dict(source=source,items=items,errors=errors)


def refresh():
    targets=[
        ('ParuVendu',[PV+'/immobilier/location/maison/'+d+'/' for d in DEPTS],pv,'#txtAnnonceTrunc'),
        ('Century 21',[C21+'/annonces/location-maison/d-'+d[-2:]+'_'+d[:-3]+'/' for d in DEPTS],century,'.has-formated-text'),
        ('LocService',[LS+'/'+p+'.html' for p in [
            'vaucluse-84/location-maison-valreas','drome-26/location-maison-montelimar',
            'drome-26/location-maison-nyons','vaucluse-84/location-maison-bollene',
            'vaucluse-84/location-maison-vaison-la-romaine','drome-26/location-maison-pierrelatte',
            'drome-26/location-maison-dieulefit','vaucluse-84/location-maison-orange']],locservice,'#accommodation-ad-description')]
    targets.extend(reseaux.targets(DEPTS))
    with ThreadPoolExecutor(5) as pool:
        results=list(pool.map(lambda args:collect(*args),targets))
    results.extend(collect_local())
    if not any(r['items'] for r in results):
        raise RuntimeError('Aucune annonce récupérée')
    data=dict(date=datetime.now().strftime('%d/%m/%Y à %H h %M'),results=results)
    temp=ROOT/'locations.tmp'
    temp.write_text(json.dumps(data,ensure_ascii=False))
    temp.replace(ROOT/'locations.json')


if __name__=='__main__':
    refresh()
