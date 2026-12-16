<img src="assets/icon.svg" width="64" height="64" alt="">

# IMMOSEARCH

Created in [T3 Code](https://t3.codes).

## Utilisation locale

Avec Python 3.10+ et curl installés, exécuter dans le dossier du projet

```sh
python3 -m pip install -r requirements.txt
python3 app.py
```

Ouvrir http://127.0.0.1:18765 et saisir le nom de la commune sans code postal.
La recherche initiale affiche les maisons en location à Valréas et dans un rayon de 30 km. Les 159 communes sont sélectionnées selon la distance entre centres géographiques fournis par geo.api.gouv.fr pour le Vaucluse, la Drôme et l’Ardèche. Le rayon ne correspond pas à une distance routière.

Exécuter `python3 valreas.py` pour actualiser le relevé local, puis recharger la page. La collecte consulte les pages départementales de ParuVendu, Century 21, FNAIM, Orpi et Citya, ainsi que huit recherches locales sur LocService et six sur Nestenn. Les annonces de ces sites peuvent être incomplètes ou retirées. Les doublons probables entre sites sont regroupés par commune, prix, surface tronquée au m² et nombre de pièces. Deux paires d’annonces FNAIM avec des loyers différents et des descriptifs similaires sont signalées séparément dans les notes. Les liens DeepSeek inaccessibles sont affichés à part. Exécuter `python3 export_locations.py` après actualisation pour régénérer le tableau CSV. Les notes manuelles du 16 décembre 2026 sont liées aux identifiants des annonces. Les autres résultats sont triés selon les mots du descriptif.

## Couverture locale

Le Site Immo et Alentoor sont consultés commune par commune ainsi que sur les pages départementales. Superimmo est parcouru par département avec pagination. L’agence Saint Martin complète ces sources. La collecte peut prendre plusieurs minutes. Le compteur par commune indique les fiches trouvées après regroupement. Une page consultée peut ne contenir aucun résultat. Les erreurs et redirections vers les ventes réduisent la couverture.

Le bouton Leboncoin ouvre une recherche sur le site. Vérifier la localisation et le rayon en arrivant sur le portail. Leboncoin exige une permission spécifique pour un accès automatisé. Le logiciel peut aussi lire une ou plusieurs pages HTML de résultats enregistrées par l’utilisateur. Le traitement se fait dans le navigateur, qui conserve les fiches reconnues en stockage local. Les imports restent hors du CSV et peuvent être effacés depuis l’interface.

`leboncoin.json` contient les annonces Leboncoin relevées le 16 décembre 2026 par un sous-agent DeepSeek (détails dans `leboncoin.md`). Elles sont fusionnées dans la sélection et le CSV, avec la source « Leboncoin » pour les pages lues et « Leboncoin via Zimo » pour les pistes non ouvertes. Ce fichier n’est pas actualisé par `valreas.py`.

Les tests se lancent avec `python3 -m unittest`.

## Autres recherches

 Les filtres et le tri s’appliquent aux pages déjà chargées. Le budget de location est mensuel.

ParuVendu est interrogé page par page (jusqu’à 99), Green-Acres uniquement sur sa première page de ventes. Les pages sont mises en cache en mémoire par périodes de dix minutes. Seuls les doublons d’URL sont supprimés. Les communes homonymes, les changements de format et les restrictions d’accès peuvent affecter les résultats. Vérifier les conditions de réutilisation des sites avant toute diffusion.
