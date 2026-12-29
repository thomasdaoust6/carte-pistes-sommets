# Pistes ouvertes sur la carte

Les conditions des pistes des Sommets, affichées sur la carte de chaque station.
Page non officielle. Les conditions et les illustrations des cartes viennent de sommets.com et leur appartiennent.

- `site/` : la page publiée (index.html, conditions.json, traces.json, cartes/).
- `.github/workflows/conditions.yml` : relit les conditions toutes les heures et publie la page.
- `outils/maj.py` : relit sommets.com et réécrit `site/conditions.json`.
- `outils/traces.txt` : points de passage de chaque piste, à modifier si une carte change.
  Ensuite : rendre le PDF à 144 ppp (`pdftoppm -r 144 -png -singlefile carte.pdf DOSSIER/hi_ss`),
  `coller_traces.py DOSSIER outils/traces.txt ss` pour chaque carte, puis `assembler_traces.py DOSSIER`.

Première mise en ligne : Settings, Pages, Source « GitHub Actions ».
