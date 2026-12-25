# Images, vidéo, 3D, vitesse

## Budget de départ
Premier écran sous 1 Mo, texte lisible sans attendre l'image, sauts de page sous 0,1. Le reste se charge en approchant.

## Images
- `width` et `height` toujours écrits. WebP ou AVIF, 2 fois la taille affichée au plus.
- Image principale : `fetchpriority="high"`, jamais `loading="lazy"`. Les autres : `loading="lazy" decoding="async"`.
- `<picture>` avec un cadrage pour le téléphone, pas seulement une taille.
```bash
cwebp -q 82 -resize 1920 0 image.jpg -o image.webp
```

- Image cadrée serré, objet coupé par le bord : la coller au bord de l'écran ou fondre ce bord (`mask-image`). Posée au milieu d'un fond uni, la coupe se voit.
- Média plein écran avec texte dessus : regarder aussi 375×553 (petit téléphone, barres affichées), 768×1024 et 844×390. L'objet est coupé ou passe sous le texte là où 390×844 et 1440×900 sont parfaits.
- Objet détouré : le rendre ou le recadrer pour qu'il remplisse son cadre, sinon il paraît petit quelle que soit la mise en page.

## Polices
Pour ne pas reprendre toujours celle des exemples (toutes libres, OFL ; `npm i @fontsource-variable/nom`, ou `@fontsource/nom` pour celles marquées *) :
franc `familjen-grotesk`, `big-shoulders-display` · calme `literata`, `commissioner` · joueur `gabarito`, `unbounded` · précis `rethink-sans` · éditorial `young-serif`*, `redaction`* · intense `anybody` (largeur variable), `syne`. Juger sur le vrai titre, en français, avec ses accents.

Trouver : fonts.google.com, fichiers et licence OFL dans le dépôt `google/fonts`. Sans téléchargement possible : police du système (`system-ui`), et la personnalité vient de la graisse, de la taille et de la composition.
WOFF2, réduite aux caractères utiles, hébergée avec le site, une seule en `preload`. `font-display: swap` et une police de secours réglée (`size-adjust`, `ascent-override` calculés, pas devinés).
```bash
uv run --with fonttools --with brotli pyftsubset police.ttf --flavor=woff2 --layout-features='*' \
  --unicodes="U+20-7E,U+A0-FF,U+152,U+153,U+178,U+2011,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2026,U+202F,U+20AC"
```
Fichiers `latin` de fontsource : l'espace fine `U+202F` et le trait insécable `U+2011` y manquent souvent. Vérifier ; s'ils manquent, partir du fichier complet de `google/fonts`, ou écrire une insécable normale `U+A0`.
Sans `U+202F` et `U+152-153`, l'espace fine et « œ » changent de police. Licence de la police à livrer avec.

## Vidéo dans la page
- H.264 `yuv420p`, `+faststart`, sans piste son, 2-6 s, et une image d'attente identique à la première image.
- Boucle invisible : tout mouvement a un nombre entier de cycles dans la durée.
- Réaction à un clic : préparer deux vidéos (boucle, bascule), les superposer, lancer la seconde et fondre en 120 ms. Plus fiable que chercher un instant dans une seule.
- Un format large et un format haut. `prefers-reduced-motion` ou `Save-Data` : seulement l'image.
- Mettre en pause hors de l'écran.
```bash
ffmpeg -framerate 30 -i %03d.jpg -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -movflags +faststart -an boucle.mp4
```

## Objet 3D qui s'ouvre au défilement
Une suite d'images est plus belle et plus sûre que du 3D en direct quand la caméra est connue d'avance.
1. Rendre 40-60 images avec fond transparent, sans flou de mouvement. Blender en ligne de commande : partir de `exemple/onde/3d/` (`site.py` décrit les plans, `scene.py` le studio, les matières et la lumière). Sans Blender : la même suite d'images se rend avec three.js dans Chrome sans fenêtre.
2. WebP avec transparence, environ 900 px de large : 25-60 Ko chacune.
3. Un `<canvas>` dans une section `sticky` ; charger à 60 % d'écran de distance (à 150 %, le téléphone chargeait tout dès l'ouverture), images clés d'abord (première, dernière, milieu) ; dessiner l'image la plus proche déjà prête, pour ne jamais montrer de vide. Si la suite est dans l'accueil, elle partirait dès l'ouverture : charger 1 image sur 4, puis le reste au premier défilement, pour garder le premier écran sous 1 Mo.
4. `createImageBitmap` ou `img.decode()` avant le premier dessin, sinon la première traversée saccade.
5. Une image fixe dans le HTML pour l'absence de JS et le mouvement réduit.
3D en direct (three.js) seulement si la personne manipule l'objet : pixels plafonnés à 2, rendu à la demande, arrêt hors écran, image fixe de secours.

## Page qui saute
La cause est presque toujours au-dessus de ce qui bouge : image sans dimensions, police qui change, bandeau ajouté tard, bouton dont le texte change, liste plus grande que son attente. Règle unique : la taille finale est connue avant l'arrivée du contenu.
