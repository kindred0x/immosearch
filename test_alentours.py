import unittest
from bs4 import BeautifulSoup
from alentours import parse, COMMUNES
from selection import selection


class TestsLocations(unittest.TestCase):
    def test_loyer(self):
        html = '''<article><a href="/louer/maison-3pieces/valreas-84600/1">
        Maison T3 <span class="property-price">695 €</span> 3 pièces • 80 m²</a></article>'''
        item, = parse(BeautifulSoup(html, 'html.parser'), 'lsi')
        self.assertEqual((item['price'], item['area'], item['rooms']), (695,80,3))

    def test_vente_et_hors_zone(self):
        html = '''<div class="item-realestate">
        <h3 class="item-title"><a href="/valreas/immobilier/1">Maison - 90 m² - 4 pièces</a></h3>
        <div class="item-price">290 000 €</div></div>'''
        self.assertFalse(list(parse(BeautifulSoup(html, 'html.parser'),'alt')))
        rent=html.replace('290 000 €','950 € / mois')
        self.assertEqual(len(list(parse(BeautifulSoup(rent,'html.parser'),'alt'))),1)
        self.assertFalse(list(parse(BeautifulSoup(rent.replace('valreas','paris'),'html.parser'),'alt')))

    def test_releve(self):
        data=selection()
        self.assertEqual(len(data['towns']),len(COMMUNES))
        urls=[]
        for x in data['items']:
            self.assertLessEqual(x['distance'],30)
            self.assertGreater(x['price'],0)
            urls.extend(item['url'] for item in [x]+x['other'])
        self.assertEqual(len(set(urls)),len(urls))
