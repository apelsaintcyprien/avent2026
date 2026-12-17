# Sources

Scripts qui ont servi à fabriquer certains éléments du projet, conservés pour pouvoir les refaire ou les adapter.

- `silhouettes/` : dessin vectoriel des 16 personnages en pied et génération des planches (PDF d'impression + DXF de découpe).
- `video-pere-claude/` : vidéo du témoin n°2 (planches de bouche, décors, montage). Réutilise le dessin de `silhouettes/`.

Les chemins en dur dans les scripts (`/home/claude/...`) sont ceux de l'espace de travail d'origine et sont à adapter. Outils utilisés : Python (Pillow, OpenCV, shapely, ezdxf), Node + Playwright, ffmpeg, police Fredoka.

Les sources des vidéos 1 et 3 à 14 n'ont pas été conservées.

- `kit-reseau/` : scripts du dossier portable pour les autres écoles (dossier `kit-reseau/` à la racine). `make_site.py` dérive le site hors ligne du site de Saint-Cyprien, `kitvid.py` retire la date des cartons titre et refait les cartons de fin, `make_docs.py` produit les trois documents PDF, `video-de-presentation.py` monte la vidéo de présentation, `final_test.js` vérifie le dossier hors ligne.
