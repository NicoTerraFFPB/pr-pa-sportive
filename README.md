# Prépa sportive

Carnet d'entraînement pour deux profils : séances de course, de frontenis et de renforcement, plan de progression (axes de travail, objectifs), suivi du poids et de la composition corporelle, rendez-vous santé, compétitions et base d'exercices pour la maison.

Ce dépôt est une copie de l'artefact Claude « Prépa sportive », mise à jour régulièrement.

- Dans Claude, les données sont enregistrées dans la base de l'artefact.
- Ouvert ailleurs (par exemple avec GitHub Pages), `index.html` garde les données dans le navigateur (localStorage). Aucune donnée personnelle n'est stockée dans ce dépôt.

`aliments.js` contient la base d'aliments (3 341 aliments, valeurs pour 100 g), adaptée de : Anses, table de composition nutritionnelle des aliments Ciqual 2025, [doi 10.5281/zenodo.17550133](https://doi.org/10.5281/zenodo.17550133), licence CC BY 4.0. Il doit rester à côté de `index.html`.

Fonctions : fiche de séance (consignes, séries à cocher, charges), suivi des repas en quantités d'aliments par famille, équivalent nutritionnel calculé, import Strava (`activities.csv` de l'archive ou GPX), import Apple Santé (`export.zip`), lecture d'une étiquette en photo (seulement dans Claude), agenda iPhone (`.ics` ou copier-coller depuis un Raccourci), export `.ics`, sauvegarde JSON.

Organisation en cinq onglets : Aujourd'hui (forme, consigne et choses à faire), Programme (semaine, compétitions, objectifs), Repas, Progrès (charge, corps, sports, historique) et Plus (exercices, suivi médical, imports et réglages).
