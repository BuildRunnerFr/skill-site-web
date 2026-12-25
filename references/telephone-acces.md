# Téléphone et accès pour tous

## Téléphone
```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="…couleur du haut de la page…">
```
| Défaut | Correction |
|---|---|
| survol resté collé après un appui | tout `:hover` dans `@media (hover: hover) and (pointer: fine)` |
| hauteur fausse, bouton sous la barre | accueil `min-height: 100svh`, application `100dvh`, jamais `100vh` |
| la page zoome dans un champ | texte du champ à 16 px ; **jamais** `user-scalable=no` |
| éclair gris à l'appui | `-webkit-tap-highlight-color: transparent` et un vrai état `:active` |
| la page défile derrière une fenêtre | `overscroll-behavior: contain` |
| bouton sous la barre du bas | `env(safe-area-inset-bottom)` |
| carrousel qui tremble | défilement natif et `scroll-snap`, ou `touch-action: pan-y` |
| texte d'un bouton sélectionné | `user-select: none` sur les commandes seulement |

- Repenser, pas rétrécir : autre cadrage de l'image (`<picture>`), autre ordre d'importance, action à portée de pouce.
- Cibles de 44 px, jamais sous 24, sans chevauchement (agrandir avec un pseudo-élément).
- Vidéo : `muted playsinline`, image d'attente, et une page qui reste belle si elle ne démarre pas (mode économie d'énergie).
- Le simulateur de Chrome ne montre ni le survol collé, ni les encoches, ni le clavier : dire que le vrai téléphone reste à essayer.

## Accès
- Éléments natifs : `<button>` agit, `<a href>` mène ailleurs. Retirer de l'ARIA plutôt qu'en ajouter.
- `lang="fr"`, un `<h1>`, titres dans l'ordre, un `<main>`, lien « Aller au contenu » en premier.
- Tout au clavier, focus visible sur tous les fonds, jamais caché sous l'en-tête collant.
- Glisser a toujours un autre chemin (boutons, flèches, champ).
- Bouton à icône : `aria-label` avec un verbe. Si un texte est visible, le nom commence par lui.
- `alt` dit ce que l'image apporte ; décor `alt=""`.
- Couleur jamais seule pour dire quelque chose.
- Son seulement après un geste qui le demande, avec un bouton pour l'arrêter.
- Reste utilisable à 320 px de large et à 200 % de zoom.
