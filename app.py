import base64
import json
import re
import subprocess
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from time import time
from urllib.parse import parse_qs, urlsplit

from bs4 import BeautifulSoup

PV = 'https://www.paruvendu.fr'
GA = 'https://www.green-acres.fr'


def slug(value):
    ascii_name = unicodedata.normalize('NFKD', value.lower().replace('œ', 'oe')).encode('ascii', 'ignore').decode()
    return re.sub('[^a-z0-9]+', '-', ascii_name).strip('-')


def number(value):
    match = re.search(r'\d+(?:[.,]\d+)?', value)
    return float(match[0].replace(',', '.')) if match else None


def parse_pv(doc):
    for card in doc.select('.blocAnnonce'):
        link = card.select_one('h3 a[href^="/immobilier/"]')
        price = card.find(string=re.compile(r'\d\s*€'))
        if not link or not price:
            continue
        title = link.get('title', '')
        area = re.search(r'([\d.,]+)\s*m²', title)
        rooms = re.search(r'(\d+)(?:/\d+)?\s*pièce', title)
        photo = re.search(r"imageElement.src\s*=\s*'([^']+)'", str(card.find('script')))
        img = card.select_one('img[src*="/media"]')
        yield dict(url=PV + link['href'], kind=title.split(' - ')[0].strip(),
                   place=link.text.strip().splitlines()[-1].strip(),
                   price=number(''.join(price.split())), area=number(area[1]) if area else None,
                   rooms=int(rooms[1]) if rooms else None,
                   image=photo[1] if photo else img['src'] if img else '')


def parse_ga(doc):
    for card in doc.select('.announce-card[data-o]'):
        attrs = {i.get('title'): i.text.strip() for i in card.select('.info-tag')}
        price = card.select_one('.info-price')
        place = card.select_one('.announce-localisation')
        img = card.select_one('img[itemprop=image]')
        url = base64.b64decode(card['data-o']).decode()
        if not price or not place or not url.startswith(GA + '/'):
            continue
        yield dict(url=url, kind=attrs.get('Type de bien', 'Bien'), place=place.text.strip(),
                   price=number(''.join(price.text.split())), rooms=number(attrs.get('Pièces', '')),
                   area=number(attrs.get('Surface habitable', '').replace('\xa0', '')),
                   image=img.get('src', '') if img else '')


@lru_cache(maxsize=128)
def fetch(url, period):
    data = subprocess.check_output(['curl', '-fsSL', '--proto', '=https', '--max-time', '12', url])
    return data


def search(source, city, mode, page):
    green = source == 'Green-Acres'
    url = GA + '/immobilier/' + city if green else f'{PV}/immobilier/{mode}/{city}/'
    if city == 'valreas' and not green:
        url = f'{PV}/immobilier/{mode}/valreas-84600/'
    if page > 1:
        url += f'?p={page}'
    try:
        doc = BeautifulSoup(fetch(url, int(time() // 600)), 'html.parser')
        cards = list((parse_ga if green else parse_pv)(doc))
        items = [dict(x, source=source) for x in cards if x['price'] and
                 re.search(r'(^|-)' + re.escape(city) + r'(-|$)', slug(x['place'].split('(')[0]))]
        more = not green and bool(doc.select_one(f'a[href$="?p={page+1}"]'))
        return dict(source=source, items=items, more=more, url=url,
                    error='' if cards else 'Aucune annonce lisible')
    except Exception as exc:
        print(source, exc, flush=True)
        return dict(source=source, items=[], more=False, url=url, error='Source indisponible')


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path)
        if path.path == '/':
            body = Path(__file__).with_name('index.html').read_bytes()
            mime = 'text/html'
        elif path.path in ('/valreas', '/valreas.json'):
            from selection import selection
            body = json.dumps(selection()).encode()
            mime = 'application/json'
        elif path.path == '/api':
            query = parse_qs(path.query)
            city = slug(query.get('city', [''])[0])
            mode = query.get('mode', [''])[0]
            page = query.get('page', ['1'])[0]
            if not city or len(city)>80 or mode not in ('vente','location') or not re.fullmatch('[1-9][0-9]?',page):
                return self.send_error(400)
            sources = ['ParuVendu']
            if mode == 'vente' and page == '1':
                sources.append('Green-Acres')
            with ThreadPoolExecutor(2) as pool:
                results = list(pool.map(lambda s: search(s, city, mode, int(page)), sources))
            body = json.dumps(results).encode()
            mime = 'application/json'
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    ThreadingHTTPServer(('127.0.0.1', 18765), Handler).serve_forever()
