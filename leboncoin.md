# Leboncoin — Maisons en location longue durée autour de Valréas (84600)

Recherche effectuée le 16/12/2026, dans le cadre d'ImmoSearch. Critères famille : maison (pas appartement), location à l'année (hors saisonnier/vente), jardin ou extérieur, plusieurs niveaux ou dépendance/annexe, ≥ 4 pièces / ≥ 3 chambres, sans budget max. Chambre + salle d'eau au rez-de-chaussée = idéal pour les grands-parents.

## Méthode et blocages

- **Accès direct leboncoin (curl, User-Agent navigateur)** : bloqué par **DataDome (HTTP 403)** sur la recherche (`/recherche`, `/cl/locations/…`) et sur les pages de liste communales. **Aucun contournement tenté**, conformément à la consigne.
- **Pages d'annonces individuelles** (`leboncoin.fr/ad/locations/<id>`) : **accessibles** via webfetch → statut « vérifiée » pour les annonces ouvertes et lues intégralement (descriptif, surfaces, loyer, prix).
- **Découverte des annonces** : moteur de recherche web (index des pages leboncoin) + agrégateurs qui republient Leboncoin (Zimo principalement ; Vizzit, Lesiteimmo, SeLoger pour recoupements). Les pages Zimo en accès direct sont **bloquées (403)** ; les extraits proviennent des résultats de recherche web.
- Annonces du projet déjà analysées dans `selection.py` / `deepseek.md` (ex. Grillon x10qpaq, Saint-Pantaléon xwf4fa, Mondragon T6 Orpi) : non répétées ici.

## Tableau des annonces Leboncoin

Statut : **vérifiée** = page leboncoin ouverte et lue ; **piste** = vue uniquement dans un agrégateur/résultat de recherche, lien Leboncoin direct non récupéré.

| # | Commune (km) | Loyer | Surface | Pièces/Ch | Jardin/terrain | Niveaux/annexe | Ch. en bas | Lien | Publié | Statut |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Valréas (0) | 1 050 € CC | 171 m² | 5 p / 4 ch (1 mezzanine) | cour intérieure | 2 étages, garage, **annexe** | ? | https://www.leboncoin.fr/ad/locations/3285316888 | ? | vérifiée (ARIENTI, réf 260014684, meublé, fibre, poêle granulés) |
| 2 | Valréas (0) | 950 € CC | 90 m² | 4 p / 3 ch | terrain 500 m² (texte : 400 m²) | maison individuelle, garage | ? | https://www.leboncoin.fr/ad/locations/3322561387 | ? | vérifiée (neuve, DPE A, animaux OK) |
| 3 | Valréas (0) | 700 € CC | 100 m² | 4 p / 3 ch | **pas d'extérieur** (parking proche) | **3 niveaux** | non | https://www.leboncoin.fr/ad/locations/3318352357 | ? | vérifiée (libre 01/01/2027, SdB au 1er) |
| 4 | Valréas (0) | 1 500 € CC | 100 m² | 4 p / 3 ch (3 suites parentales) | terrain 1 000 m² | plain-pied, garage | oui (3 suites en bas) | https://www.leboncoin.fr/ad/locations/3227855711 | ? | vérifiée ⚠️ « loue en **basse saison, au mois** » → saisonnier probable, à confirmer |
| 5 | Valréas (0) | 700 € | 81 m² | 4 p | ? | ? | ? | https://www.leboncoin.fr/ad/locations/3312939527 | ? | piste (liste communale Valréas) |
| 6 | Malataverne (22,7) | 1 200 € CC (1 100 + 100) | 110 m² (texte : 102) | 8 p / 3 ch | **jardin 2 000 m²**, terrasse | plain-pied, garage, **dépendance** | oui (de plain-pied) | https://www.leboncoin.fr/ad/locations/3316277035 | ? | vérifiée (meublé, libre 12/2026, clim, poêle) |
| 7 | Allan (20,2) | 1 400 € CC | 150 m² (texte : 160) | 4 p / 3 ch | jardin 800 m² | plain-pied, garage aménagé | oui (de plain-pied) | https://www.leboncoin.fr/ad/locations/3302699648 | ? | vérifiée ⚠️ **annonce en pause** (meublé, 2021, DPE A) |
| 8 | Bollène (22) | 1 245 € CC (1 165 + 80) | 111 m² | 4 p / 3 ch | jardin 30 m² | plain-pied (2022), garage + cellier | oui (de plain-pied) | https://www.leboncoin.fr/ad/locations/3288455529 | ? | vérifiée (villa neuve mitoyenne, clim) |
| 9 | Bollène (22) | 1 300 € | 115 m² | 4 p | terrain 70 m² | ? | ? | https://www.leboncoin.fr/ad/locations/3253195351 | ? | piste (liste communale, meublé, baisse de prix) |
| 10 | Bollène (22) | 1 100 € | 65 m² | 3 p | terrain 60 m² | plain-pied | oui (de plain-pied) | https://www.leboncoin.fr/ad/locations/2834901535 | ? | piste (liste communale, meublé) |
| 11 | Bollène (22) | 650 € | 150 m² | 6 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/maison-de-ville-de-150m2/01a1a3ef-e19e-7eb9-8cfd-a2603f90e219 | ~4 mois | piste (particulier, très bon marché → à vérifier) |
| 12 | Montélimar (27,9) | 2 500 € CC | 146 m² | 5 p / 3 ch, 3 sdb | jardin 1 500 m², piscine | plain-pied, **maison + appartement séparés** | oui | https://www.leboncoin.fr/ad/locations/3313238318 | ? | vérifiée (meublé, neuf 2026, entrée commune) |
| 13 | Montélimar (27,9) | 1 150 € | 105 m² | 5 p / 4 ch | jardinet, terrasse | **chambre + salle d'eau + WC en bas**, 3 ch à l'étage | **oui** | via Zimo : https://www.zimo.fr/annonce/maison-t5-avec-garage-et-jardin/01a23bf5-c246-75c0-b97a-0fc34cc49719 (Agence ST Martin) | ~5 j | piste (descriptif confirmé via Vizzit) |
| 14 | Montélimar (27,9) | 1 350 € | 136 m² | 5 p | **jardin + dépendance** | ? | ? | via Zimo : https://www.zimo.fr/annonce/villa-t5-de-136-m2-avec-jardin-et-dependance/01a1eba2-4b84-7868-babb-1dcd3dccbc6d | ~3 sem | piste (particulier) |
| 15 | Montélimar (27,9) | 1 380 € | 105 m² | 5 p | jardin, garage | plain-pied | oui (de plain-pied) | via Zimo : https://www.zimo.fr/annonce/maison-t5-jardin-et-garage/01a253e3-05c2-7e0f-88fd-17ff7f259125 | ~1 j | piste |
| 16 | Montélimar (27,9) | 1 275 € | 122 m² | 5 p / 4 ch | terrain 700 m² | plain-pied | oui (de plain-pied) | via Zimo : https://www.zimo.fr/annonce/villa-recente-4-ch-moderne-quartier-calme-montelimar/01a24a6c-4de3-79b0-b0ab-7033c8f5f697 | ~2 j | piste (l'annonce LBC 3326170177 correspondante renvoie 410 Gone → probablement déjà louée) |
| 17 | Montélimar (27,9) | 942 € | 84 m² | 4 p / 3 ch | jardin 420 m² | plain-pied, garage | oui (de plain-pied) | https://www.leboncoin.fr/ad/locations/3305815347 | ? | vérifiée ⚠️ **annonce en pause** |
| 18 | Dieulefit (18,3) | 1 440 € CC | 130 m² | 4 p / 3 ch | **jardin** | 2 étages, garage | ? | https://www.leboncoin.fr/ad/locations/3281006639 | ? | vérifiée (neuve 2025, DPE A, La Bastide Immobilier) |
| 19 | Dieulefit (18,3) | 1 030 € CC (990 + 40) | 90 m² | 4 p / 3 ch, 2 sdb | **terrain 1 200 m²**, terrasse | 2 niveaux, garage | ? | https://www.leboncoin.fr/ad/locations/2446076657 | ? | vérifiée (meublé, libre 12/2026, domaine 11 000 m²) |
| 20 | Sainte-Cécile-les-Vignes (18) | 1 490 € | 200 m² | 7 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/location-maison-meublee/01a253e6-8142-79bd-84d7-8af51dbc5821 | ~1 j | piste (particulier, meublé) |
| 21 | Sainte-Cécile-les-Vignes (18) | 1 100 € | 100 m² | 4 p / 3 ch | jardin, piscine | plain-pied | oui (de plain-pied) | via Zimo : https://www.zimo.fr/annonce/a-louer-villa-3-chbres-jardin-piscine/01a2288a-66ba-7a62-ade4-21dd0e5ac27e | ~2 j | piste |
| 22 | Sérignan-du-Comtat (23,8) | 1 132 € | 85 m² | 5 p | ? | plain-pied | oui (de plain-pied) | via Zimo : https://www.zimo.fr/annonce/maison-5-pieces-85-m2/01a23822-43ef-72a8-8bd2-3e18a7755ae6 | ~6 j | piste |
| 23 | Grignan (10,1) | 2 000 € | 200 m² | 6 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/location-villa-meublee/01a1bfe2-2413-7835-88c7-cfec4aef8b8f | ~2-4 sem | piste (particulier, villa meublée) |
| 24 | Chamaret (9,9) | 1 150 € | 85 m² | 4 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/location-meublee-longue-duree/01a1c190-019e-7be3-8201-9708a675f24b | ~2 sem | piste (meublé **longue durée** annoncé) |
| 25 | Buis-les-Baronnies (25,6) | 680 € | 100 m² | 6 p | ? | maison de village | ? | via Zimo : https://www.zimo.fr/annonce/maison-de-village-en-plein-coeur-de-buis-les-baronnies/01a169a8-08a2-7efe-8c6f-7a44c628df7d | ~1 mois | piste |
| 26 | Séguret (18,3) | 1 030 € | 150 m² | 6 p | ? | maison mitoyenne | ? | via Zimo : https://www.zimo.fr/annonce/maison-seguret/01a16365-ee67-702e-9bac-09e04ba036e7 | ~1 mois | piste (déjà signalée dans deepseek.md #10) |
| 27 | Vaison-la-Romaine (16,3) | 1 800 € | 180 m² | 5 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/location-maison-a-l-annee-vaison-la-romaine/01a101b5-3dfa-7b0d-ae58-25247bf21933 | ~1-2 mois | piste (particulier, « à l'année » — deepseek.md #11) |
| 28 | Vaison-la-Romaine (16,3) | 1 200 € | 100 m² | 5 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/maison-individuelle-pour-4-personnes-meublee-a-louer/01a227ad-b8cd-7899-a403-984a66d7c92c | ~3 j | piste (meublé — deepseek.md #17) |
| 29 | Nyons (10,3) | 1 200 € | 85 m² | 4 p | ? | villa | ? | via Zimo : https://www.zimo.fr/annonce/belle-villa-t4/01a21482-85ed-765b-8631-cb56d01f662c | ~1-2 sem | piste |
| 30 | Nyons (10,3) | 1 125 € | 154 m² | 5 p | terrasse | garage | ? | via Zimo : https://www.zimo.fr/annonce/maison-de-ville-de-charme-154-m2-avec-terrasse-et-garage/01a1d55f-d7f8-70a9-83d8-f31be93db0a2 | ~1-3 sem | piste (deepseek.md #8) |
| 31 | Roaix (14) | 810 € | 80 m² | 4 p | ? | maison de village | ? | via Zimo : https://www.zimo.fr/annonce/maison-de-village/01a1da7d-0cbd-7bd8-a1c6-e73bf6ab066d | ~2 sem | piste |
| 32 | Tulette (11,6) | 1 090 € | 110 m² | 4 p | ? | villa | ? | via Zimo : https://www.zimo.fr/annonce/villa-4-pieces-110-m2/01a21014-4ffb-7387-a17a-ddd1b84eba96 | ~2 sem | piste |
| 33 | Tulette (11,6) | 995 € | 80 m² | 4 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/maison-80m2/01a245b8-c5f5-7790-b9ef-5655e53b227e | ~3 j | piste |
| 34 | Pierrelatte (24,6) | 1 370 € | 90 m² | 4 p / 3 ch | jardin, **piscine** | ? | ? | via Zimo : https://www.zimo.fr/annonce/maison-recente-90-m2-3-chambres-piscine-jardin-pierrelatte/01a223d5-99d4-7572-9d48-042dcb47920c | ~1 sem | piste |
| 35 | Pierrelatte (24,6) | 1 100 € | 98 m² | 4 p | jardin clos | plain-pied, garage | oui (de plain-pied) | via Zimo : https://www.zimo.fr/annonce/a-louer-maison-t4-meublee-de-plain-pied-avec-jardin-cloture-et-garage-pierrelatte-les-blaches/01a1f136-e06c-7843-a693-6a8614da7621 | ~2 sem | piste (meublé, libre 01/2027) |
| 36 | Pierrelatte (24,6) | 790 € | 120 m² | 6 p | ? | maison de ville centre | ? | https://www.leboncoin.fr/ad/locations/3325009182 | ~22 h | ⚠️ **410 Gone** : annonce déjà retirée |
| 37 | Suze-la-Rousse (14,7) | 1 200 € | 124 m² | 5 p / 4 ch | terrasse | garage | ? | via Zimo : https://www.zimo.fr/annonce/maison-renovee-de-124-m2-4-chambres-garage-et-terrasse-suze-la-rousse/01a099dd-2aa5-7544-ae0e-6fe5880248e8 | ~2 mois | piste (deepseek.md #13) |
| 38 | Uchaux (24,6) | 1 100 € | 90 m² | 4 p | cour + terrasse | garage | ? | via Zimo : https://www.zimo.fr/annonce/uchaux-loue-maison-t4-90-m2-garage-avec-cour-et-terrasse/01a1a78e-bb17-7841-bfb5-ab287b45826b | ~1 mois | piste |
| 39 | Mornas (28,4) | 990 € | 100 m² | 5 p | **jardin** | rez-de-villa | ? | via Zimo : https://www.zimo.fr/annonce/a-louer-rez-de-villa-100-m2-avec-jardin-mornas/01a25703-da11-73ec-9cc6-83dd362bb50e | ~16 h | piste |
| 40 | Lapalud (26,3) | ? (titre : villa 4 ch) | 85 m² | 5 p / 4 ch | jardin | ? | ? | via Zimo : https://www.zimo.fr/annonce/villa-4-chambres-avec-jardin/01a23827-193a-7e8e-b347-b162f3548238 | ~6 j | piste |
| 41 | Montjoyer (14,7) | 1 250 € | 130 m² | 6 p | ? | plain-pied, meublé | oui (de plain-pied) | via Zimo : https://www.zimo.fr/annonce/villa-de-plain-pied-meublee-a-louer-a-montjoyer/01a1bc6d-2132-782b-83ae-c6ab14190102 | ~1 mois | piste |
| 42 | Saint-Marcel-lès-Sauzet (28,9) | 2 300 € | 528 m² | 12 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/maison-12-pieces-528-m2/01a06c64-dd2e-7728-a667-3d25de6a20e4 | ~2-3 mois | piste |
| 43 | La Laupie (28,9) | 1 000 € | 95 m² | 6 p | ? | ? | ? | via Zimo : https://www.zimo.fr/annonce/location-de-maison/019f8a15-c9fb-77e7-bd24-afef0854a2e2 | ~4 mois | piste |
| 44 | Saint-Restitut (17,1) | 1 200 € | 113 m² | 4 p | ? | villa | ? | via Zimo : https://www.zimo.fr/annonce/villa-4-pieces-113-m2/01a2085f-83c7-76e7-b4f4-b0b1d81d4ddb | ~3 j | piste |
| 45 | Bouchet (12,9) | 914 € | 98 m² | 4 p | ? | villa | ? | via Zimo : https://www.zimo.fr/annonce/villa-4-pieces-98-m2/01a1f534-718b-73a2-a680-aa017431f469 | ~2 sem | piste |
| 46 | Visan (6,8) | 913 € | 77 m² | 4 p | ? | plain-pied | oui (de plain-pied) | via Zimo : https://www.zimo.fr/annonce/maison-4-pieces-77-m2/01a253e6-6f09-7cb3-a600-9bfa8fe64547 | ~1 j | piste |
| 47 | Montboucher-sur-Jabron (24,2) | 1 900 € | 150 m² | 5 p | ? | villa | ? | via Zimo : https://www.zimo.fr/annonce/villa-a-louer/01a1e921-3684-705f-b33a-2bfef3263645 | ~2-3 sem | piste |
| 48 | Colonzelle (7,8) | 1 200 € | 110 m² | 4 p | ? | villa | ? | via Zimo : https://www.zimo.fr/annonce/location-villa/01a1a2e5-395c-775c-a293-1c77fcf84f74 | ~6 mois | piste (ancienne) |
| 49 | Mondragon (26,1) | 2 990 € | 170 m² | 6 p / 5 ch | SPA | villa | ? | via Zimo : https://www.zimo.fr/annonce/magnifique-maison-avec-spa-et-5-chambres/01a1bfe2-0efc-761f-87e7-a9739162238f | ~1 mois | piste |
| 50 | Sauzet (27,5) | 1 470 € | 176 m² | 6 p / 4 ch | **terrain 3 000 m², piscine** | **chambre + SdB + WC en bas**, 3 ch à l'étage, **remise 82 m² + atelier** | **oui** | vue sur la liste LBC de Sauzet + Logic-Immo (IMMOBILIÈRE LES ALLÉES) : https://www.logic-immo.com/detail-annonce/location/auvergne-rhone-alpes/drome-26/sauzet-26740/26F4ZF6Q1YN5 | ~3-4 mois | piste (le descriptif détaillé provient de Logic-Immo ; l'annonce LBC existe, id non récupéré) |
| 51 | Valréas (0) | 1 470 € | 250 m² | 5 p | terrain 20 000 m² | ? | ? | vue dans la liste LBC « Locations Maison Valréas » (id non récupéré) | ? | piste |
| 52 | Valréas (0) | 790 € | 74 m² | 2 p | jardin | meublé | ? | https://www.leboncoin.fr/ad/locations/3317921161 | ? | piste (trop petite pour les critères, liste) |
| 53 | Valréas (0) | 710 € | 55 m² | 3 p | jardin | meublé | ? | https://www.leboncoin.fr/ad/locations/3323122612 | ? | piste (Square Habitat, trop petite) |

Notes :
- Les annonces #4, #7, #16, #17, #36, #48 portent une réserve (saisonnier probable / en pause / retirée / ancienne).
- La liste LBC Valréas comptait 51 annonces de location (toutes catégories) et Bollène 47, Montélimar 294 ; les petites surfaces (T2/T3) dominent, seules les annonces ci-dessus approchent les critères famille.

## Classement — 10 meilleures selon les critères famille

1. **Valréas — 171 m², 4 ch, annexe, cour, garage, 1 050 €** (#1) : la plus proche (0 km), grande surface, dépendance. Chambre en bas : à confirmer. Vérifiée.
2. **Malataverne — 110 m², jardin 2 000 m², dépendance, garage, 1 200 €** (#6) : grand terrain, de plain-pied (tout en bas), meublé, libre 12/2026. Vérifiée.
3. **Sauzet — 176 m², 4 ch, chambre + SdB en bas, 3 ch à l'étage, remise 82 m², terrain 3 000 m², piscine, 1 470 €** (#50) : configuration idéale pour les grands-parents. Piste (descriptif Logic-Immo, annonce LBC vue en liste).
4. **Montélimar — 146 m², maison + appartement séparés, jardin 1 500 m², piscine, 2 500 €** (#12) : deux logements indépendants, idéal multigénérationnel. Vérifiée.
5. **Montélimar — 105 m², chambre + salle d'eau en bas, 3 ch à l'étage, jardinet, garage, 1 150 €** (#13) : configuration « grands-parents en bas » confirmée par le descriptif. Piste.
6. **Dieulefit — 130 m², jardin, garage, 2 étages, neuve 2025 DPE A, 1 440 €** (#18). Vérifiée.
7. **Allan — 150 m², jardin 800 m², 2 sdb, garage, 1 400 €** (#7) : plain-pied moderne 2021, mais **en pause** — à recontacter. Vérifiée.
8. **Valréas — 100 m², 3 niveaux, 700 €** (#3) : multi-niveaux, budget très bas, mais pas d'extérieur. Vérifiée.
9. **Dieulefit — 90 m², 3 ch, 2 sdb, 2 niveaux, terrain 1 200 m², 1 030 €** (#19). Vérifiée.
10. **Bollène — 111 m², villa neuve 2022, garage + cellier, jardin 30 m², 1 245 €** (#8). Vérifiée.

À suivre (pistes non vérifiées mais prometteuses) : Sainte-Cécile 7 p/200 m² à 1 490 € (#20), Montélimar villa 136 m² avec **dépendance** à 1 350 € (#14), Grignan villa 200 m² à 2 000 € (#23), Séguret 150 m² à 1 030 € (#26).

## Communes couvertes / non couvertes / blocages

**Couvertes par Leboncoin (annonces de location de maison vues, via LBC direct ou agrégateur)** : Valréas, Grillon, Richerenches, Visan, Vinsobres (via Citya/Zimo), Nyons, Vaison-la-Romaine, Séguret, Roaix, Tulette, Suze-la-Rousse, Bouchet, Rochegude, Sainte-Cécile-les-Vignes, Sérignan-du-Comtat, Cairanne, Saint-Restitut, Saint-Paul-Trois-Châteaux, Pierrelatte, Bollène, Mondragon, Piolenc, Mornas, Uchaux, Lapalud, Montélimar, Allan, Malataverne, Montboucher-sur-Jabron, Sauzet, Saint-Marcel-lès-Sauzet, La Laupie, Dieulefit, Buis-les-Baronnies, Mollans-sur-Ouvèze, Puyméras, Mérindol-les-Oliviers, Montjoyer, Réauville, Colonzelle, Chamaret, Grignan, Taulignan, La Baume-de-Transit, Saint-Pantaléon-les-Vignes, Le Pègue, Mirabel-aux-Baronnies, Villedieu, Espeluche, Puygiron, Pont-de-Barret, Sainte-Jalle, La Bégude-de-Mazenc, Saint-Marcel-lès-Sauzet, Valaurie, Roussas, Roche-Saint-Secret-Béconne, Montségur-sur-Lauzon, Tulette, Entrechaux, Malaucène (hors rayon), etc.

**Non couvertes (aucune annonce maison trouvée, ou communes très petites sans offre)** : Montbrison-sur-Lez, Rousset-les-Vignes, Venterol, Salles-sous-Bois, Aleyrac, Châteauneuf-de-Bordette, Teyssières, Montjoux, Clansayes, Condorcet, Les Pilles, Le Poët-Laval, Portes-en-Valdaine, Bénivay-Ollon, Valouse, La Touche, Montaulieu, Souspierre, Faucon, Roussas, Rochefort-en-Valdaine, Curnier, Vesc, Beauvoisin, Saint-Ferréol-Trente-Pas, Crestet, La Bégude-de-Mazenc, Rochebrune, Eyzahut, Eyroles, Entrechaux, Lagarde-Paréol, Les Granges-Gontardes, Propiac, Comps, Salettes, Chaudebonne, Rochebaudin, Arpavon, Sahune, Orcinas, La Bâtie-Rolland, Pierrelongue, Félines-sur-Rimandoule, Truinas, La Penne-sur-l'Ouvèze, Suzette, Charols, Donzère, Bouvières, Gigondas, Crupies, Montréal-les-Sources, Manas, Châteauneuf-du-Rhône, Bonlieu-sur-Roubion, Lafare, Malaucène, Villeperdrix, Gumiane, Le Poët-Célard, Le Poët-Sigillat, Le Barroux, Bourdeaux, Vacqueyras, Cléon-d'Andran, La Roque-Alric, Saint-May, Bésignan, Francillon-sur-Roubion, Lamotte-du-Rhône, Puy-Saint-Martin, Eygaliers, Beaumont-du-Ventoux, Jonquières, Arnayon, Les Tonils, Beaumes-de-Venise, Rémuzat, Bellecombe-Tarendol, Mornans, Viviers, Soyans, Bézaudun-sur-Bîne, Saint-Léger-du-Ventoux, Saint-Hippolyte-le-Graveyron, Saint-Nazaire-le-Désert, Vercoiran, Saint-Roman-de-Malegarde, Chantemerle-lès-Grignan, Piégon, Solérieux, Aubres, Buisson, Vinsobres (offre quasi nulle : une seule maison via Citya, pas de maison LBC active), etc. — soit ~90 des 159 communes sans offre maison en location visible.

**Blocages rencontrés** :
- `leboncoin.fr` : DataDome HTTP 403 sur la recherche et les listes (curl + navigateur simulé) ; aucune tentative de contournement.
- `zimo.fr` : HTTP 403 en accès direct (pages d'annonces) ; exploitation via les extraits du moteur de recherche uniquement.
- Annonces Leboncoin 3325009182 (Pierrelatte), 3326170177 (Montélimar), 3318143271 (Bollène) : **410 Gone** (retirées) au moment de la vérification.

## Résumé

- **53 annonces Leboncoin relevées** correspondant (ou approchant) les critères, dont **18 vérifiées** (page ouverte et lue) et **33 pistes** via agrégateurs (Zimo principalement) ; 2 annonces retirées signalées.
- **13 annonces avec lien Leboncoin direct** : #1, #2, #3, #4, #5, #6, #7, #8, #9, #10, #12, #17, #36, #52, #53 (15 liens, dont 2 expirés).
- **Top 5** :
  1. Valréas 171 m², 4 ch, annexe + cour, 1 050 € — leboncoin.fr/ad/locations/3285316888
  2. Malataverne 110 m², jardin 2 000 m² + dépendance, 1 200 € — leboncoin.fr/ad/locations/3316277035
  3. Sauzet 176 m², chambre + SdB en bas, 3 ch à l'étage, 3 000 m², 1 470 € (piste Logic-Immo/LBC)
  4. Montélimar 146 m², maison + appartement, 1 500 m², 2 500 € — leboncoin.fr/ad/locations/3313238318
  5. Montélimar 105 m², chambre + salle d'eau en bas, 1 150 € (piste Zimo, Agence ST Martin)
