"""Pages publiques des réseaux d’agences, pour la recherche autour de Valréas."""
import re
import time
from bs4 import BeautifulSoup
from app import fetch, number, slug

FNAIM='https://www.fnaim.fr'
ORPI='https://www.orpi.com'
CITYA='https://www.citya.com'
NEST='https://nestenn.com'


def text(el):
    return ' '.join(el.get_text(' ',strip=True).split()) if el else ''


def listing(url,place,price,area,rooms,image=''):
    return dict(url=url,place=place,price=number(price.replace(' ','')),area=number(area),
                rooms=number(rooms or ''),kind='Maison',image=image)


def fnaim(doc):
    for card in doc.select('.itemInfo'):
        link=card.select_one('a[href^="/annonce-immobiliere/"]')
        info=re.search(r'Maison (?:([0-9]+) pièces? )?([\d.,]+)\s*m² (.+?) \d{5} ([\d ]+)\s*€',text(card))
        if link and info:
            rooms,area,town,price=info.groups()
            img=card.select_one('img')
            yield listing(FNAIM+link['href'],town,price,area,rooms,img.get('data-src') or img.get('src','') if img else '')


def orpi(doc):
    for link in doc.select('a[href^="/annonce-location-maison-"]'):
        info=re.search(r'Maison (\d+) pièces? ([\d.,]+) m 2 (.+)',text(link))
        price=re.search(r'([\d ]+) €',text(link.find_parent(class_='c-estate-thumb')))
        if info and price:
            yield listing(ORPI+link['href'],info[3].split(' - ')[0],price[1],info[2],info[1])


def citya(doc):
    for card in doc.select('.property-card'):
        link=card.select_one('a[href^="https://www.citya.com/annonces/location/maison/"]')
        m=re.search(r'([\d ]+) € (.+?) \(\d{5}\) Maison (\d+) pièces? ([\d.,]+)m²',text(card))
        if link and m:
            yield listing(link['href'],m[2],m[1],m[4],m[3])


def nestenn(doc):
    for link in doc.select('.bien_item_full a[href*="-ref-"]'):
        m=re.search(r'Maison à louer ([\d.,]+)m² (\d+) pièces?.*?([\d ]+) €',text(link.parent.parent))
        if m and re.fullmatch('[a-z0-9-]+-ref-[0-9]+',link['href']):
            img=re.search(r"https://[^']+",str(link.div.get('style',''))) if link.div else None
            yield listing(NEST+'/'+link['href'],'',m[3],m[1],m[2],img[0] if img else '')


def targets(depts):
    return [
        ('Agence Saint Martin',['https://www.agence-saint-martin.fr/louer'],saint_martin,'p.asm-prose-justify'),
        ('Orpi',[ORPI+'/annonces-immobilieres-'+d[:-3]+'/louer-maison/' for d in depts],orpi,'.s-cms'),
        ('FNAIM',[FNAIM+'/liste-annonces-immobilieres/18-location-maison-'+d+'.htm' for d in depts],fnaim,'#description'),
        ('Citya',[CITYA+'/annonces/location/maison/'+d for d in depts],citya,'.advert-detail-layout__description, [itemprop=description]'),
        ('Nestenn',[NEST+'/location/maison/'+c for c in ['valreas-84600','montelimar-26200','nyons-26110','bollene-84500','vaison-la-romaine-84110','dieulefit-26220']],nestenn,'p.mt_1rem.mobile_textAL')]


def saint_martin(doc):
    for a in doc.select('a[href^="/bien/"]'):
        if not a.h3 or not re.search(r'\b(maison|villa|mas|pavillon)\b',text(a.h3),re.I):
            continue
        price=re.search(r'([\d ]+) € /mois',text(a))
        info=re.search(r'([\d.,]+) m² (\d+) p\.',text(a))
        if price and info:
            yield listing('https://www.agence-saint-martin.fr'+a['href'],
                          text(a.h3.find_next_sibling()),price[1],info[1],info[2])
