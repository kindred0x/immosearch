"""Exporte les fiches et les liens secondaires pour un tableur francophone."""
import csv
from pathlib import Path
from selection import selection


def export():
    data = selection()
    with Path(__file__).with_name('maisons-valreas.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.writer(stream, delimiter=';')
        writer.writerow(['Commune','Distance (km)','Loyer (€)','Surface (m²)','Pièces','Atouts','Observations','Source','Annonce','Autres liens probables','Relevé'])
        for x in data['items']:
            fields = [x['place'],x['distance'],x['price'],x['area'],x['rooms']]
            writer.writerow([str(v).replace('.',',') if isinstance(v,float) else v for v in fields] +
                            [x['tag'],x['note'],x['source'],x['url'],' | '.join(a['url'] for a in x['other']),data['date']])


if __name__ == '__main__':
    export()
