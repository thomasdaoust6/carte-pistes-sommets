# Pistes ouvertes sur la carte

**Voir la page : https://thomasdaoust6.github.io/carte-pistes-sommets/**

Les conditions des pistes des Sommets, affichées sur la carte de chaque station.
Page non officielle. Les conditions et les illustrations des cartes viennent de sommets.com et leur appartiennent.

- `site/` : la page publiée (index.html, conditions.json, traces.json, cartes/).
- `.github/workflows/conditions.yml` : relit les conditions toutes les heures et publie la page.
- `outils/maj.py` : relit sommets.com et réécrit `site/conditions.json`.
- `outils/traces.txt` : points de passage de chaque piste, à modifier si une carte change.
  Ensuite : rendre le PDF à 144 ppp (`pdftoppm -r 144 -png -singlefile carte.pdf DOSSIER/hi_ss`),
  `coller_traces.py DOSSIER outils/traces.txt ss` pour chaque carte, puis `assembler_traces.py DOSSIER`.

La mise en ligne utilise Settings, Pages, Source « GitHub Actions ».
