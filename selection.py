import json
import re
from pathlib import Path

# Observations vérifiées dans les descriptifs du 16 décembre 2026.
NOTES = {
    'location-maison-78m-grillon-84600-x10qpaq': (104, 'Grand terrain clos et terrasse', 'Trois chambres et salle d’eau à l’étage, WC à chaque niveau, remise et séjour climatisé. Aucune chambre en bas mentionnée.'),
    'location-maison-98m-bouchet-26790-xxgylb': (103, 'Jardin clos et garage', 'Trois chambres à l’étage, deux WC et climatisation dans le salon.'),
    'location-maison-123m-saint-pantaleon-les-vignes-26770-xwf4fa': (85, 'Quatre chambres à l’étage', 'Salle d’eau et WC à chaque niveau. Terrasse et garage avec mezzanine. Jardin non précisé.'),
    'location-maison-91m-grillon-84600-xxsfi9': (86, 'Terrain clos et arboré', 'Maison de plain-pied avec trois chambres et terrain de 1 000 m². Pas d’annexe habitable annoncée.'),

    'location-maison-160m-montboucher-sur-jabron-26740-x11u993': (107, 'Suite à un niveau séparé', 'Trois chambres et une salle de douche, puis une suite et une salle de jeux au niveau inférieur. Jardin et piscine. Vérifier les escaliers et la sécurité de la piscine.'),
    'location-maison-313m-montelimar-26200-x12hj8g': (95, 'Quatre suites et jardin', 'Chaque suite dispose de sa propre salle d’eau. Grande terrasse, jardin et garages. Vérifier la répartition des chambres.'),
    '34219742': (97, 'Jardin clos de murs', 'Salon et cuisine au rez-de-chaussée, trois chambres à l’étage, WC à chaque niveau. Pas de chambre en bas mentionnée.'),

    'location-maison-176m-sauzet-26740-xxawpn': (113, 'Une chambre et sanitaires à chaque niveau', 'Une chambre, salle de bains et WC en bas. Trois chambres, salle d’eau et WC à l’étage. Terrain de 3 000 m² avec piscine, atelier et remise de 82 m². Vérifier la sécurité de la piscine.'),
    'location-maison-143m-puygiron-26160-x12bf3p': (112, 'Suite parentale en bas', 'Suite avec dressing et salle d’eau, WC séparés. Trois chambres à l’étage. Jardin dont la clôture est annoncée à venir, à vérifier.'),
    'location-maison-118m-montboucher-sur-jabron-26740-x11thu5': (108, 'Trois chambres de plain-pied', 'Une quatrième chambre à l’étage, terrain clos et arboré de 863 m². Vérifier la répartition des salles d’eau.'),
    'location-maison-315m-allan-26780-x123baq': (102, 'Deux étages et piscine', 'Maison meublée avec deux suites au premier, chambres au second et pièce modulable de 40 m². Terrain et piscine. Confirmer le nombre de chambres et la disponibilité.'),
    '18994066-maison-90-m-4-pieces': (87, 'Valréas avec jardin de 400 m²', 'Trois chambres et garage. Vérifier les niveaux, la disponibilité et les conditions du bail.'),

    '53289636': (109, 'Chambre et salle d’eau en bas', 'Jardin, garage et terrasse. Une chambre avec salle d’eau en bas, trois autres et une seconde salle d’eau à l’étage selon le texte. Confirmer le nombre de chambres, la fiche indique quatre pièces.'),
    '53289612': (110, 'Chambre, douche et WC en bas', 'Jardin et terrasse. Une chambre, salle d’eau et WC au rez-de-chaussée. Trois chambres, salle de bains et WC à l’étage. Clôture à vérifier.'),
    'annonce-location-maison-t6-mondragon-84430-e34f483f-b612-4465-944b-b94a76f011d0': (111, 'Deux chambres en bas et jardin clos', 'Mas meublé sur une parcelle close de 940 m². Salle d’eau et WC à chaque niveau. Le descriptif annonce deux chambres en bas et trois en haut, la fiche en indique quatre au total. À confirmer.'),
    'annonce-location-maison-t5-bollene-84500-c82f7505-a803-4f8d-80f0-c09e107dae44': (105, 'Jardin clos et piscine', 'Quatre chambres à l’étage. Piscine annoncée sécurisée et grange attenante. Aucun logement indépendant confirmé.'),
    'annonce-location-maison-t4-pierrelatte-26700-8ff0312a-2367-45f6-b00f-bd98bdea7cb9': (101, 'Deux niveaux et piscine', 'Villa meublée sur 754 m². Salle d’eau et WC en bas, trois chambres à l’étage. Sécurité de la piscine à vérifier.'),
    'exclusivite-maison-a-louer-4-chambres-saint-paul-trois-chateaux-ref-39774486': (95, 'Quatre chambres avec sanitaires privés', 'Grand terrain et piscine. Chaque chambre a sa salle de bains ou sa salle d’eau. Vérifier la répartition des chambres et la sécurité de la piscine.'),
    '53293320': (94, 'À Valréas, de plain-pied', 'Villa avec jardin, terrasse et trois chambres. Vérifier si une partie permet de préserver l’intimité des grands-parents.'),
    '53097559': (76, 'Trois niveaux en centre-ville', 'Trois chambres et garage, jardin non mentionné. Une seconde annonce indique 655 € pour un descriptif identique. Confirmer le loyer.'),
    '53097565': (77, 'Trois chambres à l’étage', 'Terrasse couverte et cour commune. Une seconde annonce indique 910 € pour un descriptif similaire. Confirmer le loyer.'),

    '1296965374A1KILHMN000': (100, 'Chambre au rez-de-chaussée', 'Rez-de-chaussée aménagé PMR avec chambre de 20 m², douche et WC. Deux chambres à l’étage. Petit jardin partagé et non clôturé. Surface à confirmer, 93 ou 100 m².'),
    '1298537411A1KILHMN000': (99, 'Grand terrain clos', 'Cinq chambres aux étages, douche et WC en bas. Terrain clos de 6 000 m² avec piscine, sécurité à vérifier. Corps de ferme à rénover. Secteur Cairanne, adresse et surface à confirmer.'),
    '15929849665': (98, 'Quatre chambres à l’étage', 'Terrain de 300 m². Séjour de 38 m² et WC en bas. Chambres et salle de bains à l’étage. Vérifier la clôture et l’usage privatif du terrain.'),
    '1293021049A1KILHMN000': (97, 'Trois niveaux', 'Terrain de 450 m². Salle d’eau en bas, trois chambres au premier et une sous les toits. Vérifier la clôture.'),
    '1294139587A1KILHMN000': (96, 'Jardin de 94 m²', 'Terrasse privative, séjour et WC en bas. Trois chambres et salle de bains à l’étage.'),
    '2172327696': (95, 'Disposition à confirmer', 'Quatre chambres et jardin clos arboré de 900 m². Demander le plan et confirmer les charges de 25 €.'),
    'p-cf-116896324009': (90, 'Disposition à confirmer', 'Maison meublée avec jardin et garage. Vérifier les niveaux et le nombre de chambres.'),
    '1296521183A1KILHMN000': (89, 'Alternative de plain-pied', 'Trois chambres dont une suite avec douche et dressing. Jardin. Pas de logement séparé annoncé.'),
    '1298108607A1KILHMN000': (75, 'Cour clôturée', 'Deux niveaux et trois chambres à l’étage. Cour clôturée, jardin non précisé.'),
}


def selection():
    data=json.loads(Path(__file__).with_name('locations.json').read_text())
    towns=json.loads(Path(__file__).with_name('communes.json').read_text())
    notes=dict(NOTES)
    # Annonces Leboncoin relevées par le sous-agent DeepSeek (voir leboncoin.md).
    distance={n:d for d,n,_ in towns}
    lbc={'Leboncoin':[],'Leboncoin via Zimo':[]}
    for x in json.loads(Path(__file__).with_name('leboncoin.json').read_text()):
        source='Leboncoin' if 'leboncoin.fr' in x['url'] else 'Leboncoin via Zimo'
        notes[x['url'].rstrip('/').split('/')[-1]]=(x['score'],x['tag'],x['note'])
        lbc[source].append(dict(url=x['url'],kind='Maison',place=x['place'],price=x['price'],area=x['area'],rooms=x['rooms'],
                                image='',distance=distance[x['place']],source=source,description=''))
    data['results']+=[dict(source=k,items=v,errors=[]) for k,v in lbc.items()]
    groups={}
    # Préférer les descriptifs détaillés des agences aux reprises de portails.
    priority=['Orpi','ParuVendu','Century 21','FNAIM','Nestenn','Superimmo','Le Site Immo','Alentoor','Citya','LocService']
    for result in sorted(data['results'],key=lambda r:priority.index(r['source']) if r['source'] in priority else 99):
        for x in result['items']:
            text=x.pop('description').lower()
            if 'senioriales' in text:
                continue
            ref=x['url'].rstrip('/').split('/')[-1]
            if result['source']=='FNAIM':
                ref=x['url'].split('/')[-2]
            price={'53034846':590,'52321325':890}.get(ref,x['price'])
            key=(x['place'],price,int(x['area'] or 0),x['rooms'])
            # Les diffuseurs arrondissent parfois la surface dans des sens opposés.
            if x['area'] and key not in groups:
                key=next((k for k,v in groups.items() if k[:2]==key[:2] and
                          v['area'] and abs(v['area']-x['area'])<(2.5 if x['source'].startswith('Leboncoin') else 1) and
                          (not k[3] or not x['rooms'] or k[3]==x['rooms'])),key)
            if key in groups:
                groups[key]['other'].append(dict(url=x['url'],source=x['source'],price=x['price']))
                continue
            garden=bool(re.search(r'\bjardin\b|\bterrain (?:clos|de|arboré)',text))
            levels=bool(re.search(r'\bétage|(?:deux|trois|[2-9]) niveaux|niveaux\s*:\s*[2-9]|\bdépendance|studio indépendant',text))
            score=40*garden+20*levels+min(x['rooms'] or 0,10)
            tags=(['Jardin ou terrain'] if garden else [])+(['Étage ou annexe'] if levels else [])
            note=notes.get(ref)
            x['score'],x['tag'],x['note']=note or (score,' · '.join(tags) or 'À vérifier','Indices relevés automatiquement. Vérifier le plan et les extérieurs dans l’annonce.')
            x['match']=x['score']>=96 or (note is None and garden and levels)
            x['other']=[]
            x['text']=' '.join(text.split())[:1500]
            groups[key]=x
    coverage=[dict(name=n,distance=d,code=c[0],checked=[r['source'] for r in data['results'] if n in r.get('checked',[])]) for d,n,c in towns]
    return dict(incomplete={r['source']:len(r['errors']) for r in data['results'] if r['errors']},towns=coverage,sources=[r['source'] for r in data['results'] if r['items']],date=data['date'],items=sorted(groups.values(),key=lambda x:-x['score']),
                errors=sum(len(r['errors']) for r in data['results']))
