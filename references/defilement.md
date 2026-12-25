# Défilement et passages entre sections

**Cette fiche sert quand la personne a demandé des scènes au défilement, ou accepté celle qu'on lui a proposée.** Sinon : défilement normal, coupes nettes, et on referme. Seule la partie « D'une page à l'autre » peut servir sans demande, si le site a plusieurs pages.

Trois exemples testés. `exemple/passages/` : huit passages ; lire `style.css`, un bloc numéroté par scène (la page HTML est générée, inutile de l'ouvrir). `exemple/talon/` : une vraie page dont l'accueil est lui-même la scène, avec un passage inventé pour elle. `exemple/horloge/` : même méthode, sujet opposé ; couvercle qui pivote et balancier qui tire la section suivante. Reprendre le mécanisme, redessiner la scène.

## Écrire la partition avant le code
Une ligne par section, dans `plan.md`, sous la table de direction :

| Section | Ce qu'on y comprend | Passage vers la suivante | Pourquoi celui-là |
|---|---|---|---|

- Le passage dit quelque chose : le temps passe, on entre, on ouvre, ça s'accumule. S'il irait aussi bien ailleurs, mettre une coupe nette.
- **La coupe nette est le passage normal** : une couleur s'arrête, l'autre commence, bord franc, composition différente. Une ou deux scènes fortes par page, jamais deux de suite, jamais deux fois la même.
- **Partir de l'objet, pas du catalogue.** Lister cinq gestes du métier (déchirer un carnet à souches, lever un store, tourner une bague, ouvrir une porte), garder celui qui raconte le mieux, puis seulement chercher sa technique dans le tableau. Inventer un neuvième passage est le cas normal.
- Même passage jamais deux fois au défilement. Il peut revenir une fois en réponse à un geste : la feuille qui se déchire quand on envoie le formulaire.

## Combien au plus, une fois demandées
| Site | Scènes fortes, maximum | Où |
|---|---|---|
| Lancement, produit, marque | 2, 3 au plus | accueil, démonstration |
| Portfolio, hôtel, lieu, événement | 1 ou 2 | l'entrée, le changement d'ambiance |
| Resto, garage, commerce : on vient pour une info pressée | 0 ou 1, courte | jamais entre la personne et prix, horaires, téléphone |
| Métier d'art, atelier : on vient pour être rassuré | 1 ou 2 | l'accueil, puis une idée reçue à défaire ; prix et téléphone en lien direct dès le premier écran |
| Boutique | 0 dans la liste, le panier, le paiement | fiche d'un produit phare |
| Presse, blog, application | 0 | passage animé d'une page à l'autre, court |

C'est le travail de la page qui compte, pas le métier du client : une appli vendue à des artisans est un lancement, la page d'un artisan est un commerce.

## Trouver la technique
| Passage | Il raconte | Technique | Longueur |
|---|---|---|---|
| 1 Même cadre | l'état change, pas le lieu | deux plans superposés au pixel près, `clip-path: inset()` | 260 |
| 2 Iris | on ouvre, on regarde | `clip-path: polygon()` à 8 points, depuis l'objet | 280 |
| 3 Lames | on découvre peu à peu | 12 bandes, `rotateX`, décalées | 270 |
| 4 Lettre-porte | on entre | `inset(… round …)` depuis le creux d'une lettre ; reste net, un `scale` de texte devient flou | 290 |
| 5 Traversée | un trajet, une durée | bande de 300vw en `translateX`, décors plus lents | 420 |
| 6 Fil conducteur | une même chose, plusieurs rôles | un objet au-dessus des plans, qui change de place, de taille, de couleur | 420 |
| 7 Feuilles | ça s'accumule | éléments posés l'un sur l'autre, légère rotation | 460 pour 4 |
| 8 Dépli | les mots suffisent | `scaleY` sur des mots en SVG, hauteur totale constante | 380 |

Longueur = hauteur de la section en `svh`. Aussi possible : suite d'images 3D (`medias-vitesse.md`), titre collé pendant que les preuves défilent à côté (un simple `sticky`), couleur de fond qui bascule d'un coup au changement de section.

## Le mécanisme
```css
.anime .scene { height: calc(var(--h) * 1svh); view-timeline: --s block; }
.anime .cadre { position: sticky; top: 0; height: 100svh; overflow: clip; }
.anime .plan  { position: absolute; inset: 0; isolation: isolate; }
.anime .m { animation: var(--k) 1s var(--e, linear) both paused; }
@supports (animation-timeline: view()) and (animation-range: contain) {
  .anime .m { animation-timeline: --s; animation-duration: auto; animation-play-state: running;
    animation-range: contain calc(var(--de, 0) * 1%) contain calc(var(--a, 100) * 1%); }
}
```
- `contain 0%` à `100%` = exactement le temps où le cadre est collé à l'écran.
- **Trois temps** : lire le premier plan (0-15 %), passer (15-80 %), lire le second (80-100 %). Sans ces paliers, rien n'est lisible.
- `animation-timeline` et `animation-range` s'écrivent **après** le raccourci `animation`, qui les remet à zéro.
- `overflow: clip`, jamais `hidden`, sur le cadre et ses parents : `hidden` casse `sticky` et la progression.
- `isolation: isolate` sur chaque plan, sinon le titre du premier passe devant le second. Exception : un objet dont les pièces passent entre les deux plans (couvercle devant le titre, derrière le mouvement) ; là, un seul plan et des `z-index` écrits à la suite.
- Un bord découpé qui doit suivre une pièce qui tourne : le même angle pour les deux, déclaré avec `@property --a { syntax: "<angle>"; inherits: true; initial-value: 0deg; }`, puis `rotate(var(--a))` et `tan(var(--a))` dans le `clip-path`. Modèle : le balancier de `exemple/horloge/`.
- Un couvercle à deux faces : `perspective()` dans le `transform` de chaque face, deux éléments, l'un finit à 90° quand l'autre commence.
- Le texte de la suite n'apparaît que quand il y a la place de le lire, pas dans un trou de 40 px.
- **Un cadre collé coupe tout ce qui dépasse, bouton compris.** Le contenu tient à 375×553 et 1280×620, ou la page reprend sa version empilée. Classe posée dans le `<head>`, même test dans `page.js` :
  `if(!matchMedia('(prefers-reduced-motion: reduce), (max-height: 500px)').matches)document.documentElement.classList.add('anime')` Sans elle, les plans s'empilent en sections normales : c'est aussi la version sans JS et la version calme.
- Bouton ou lien dans un plan qui sort : `99.9% { visibility: visible } 100% { visibility: hidden }` à la fin de ses images clés (l'inverse pour un plan qui entre). Sans JS, et ça marche en remontant. Sinon la touche Tab tombe dans un plan caché.
- Chrome, Edge et Safari 26 l'ont ; Firefox depuis la version 159 (27 octobre 2026). Pour les autres, `exemple/passages/page.js` avance les mêmes animations en 25 lignes ; `?secours` dans l'adresse force ce mode pour l'essayer.

## Quand l'accueil est la scène
- Titre, phrase et bouton sont entiers et immobiles à 0 %, et le restent jusqu'à 10 % : la page doit marcher pour quelqu'un qui ne descend pas.
- Dans le HTML : l'accueil d'abord, le plan découvert ensuite. Empilés, ils se lisent dans cet ordre.
- Un bout du plan suivant, une perforation, un bord qui dépasse : on devine qu'il se passe quelque chose, sans écrire « défilez ».

## Ce qui fait un beau défilement
- La page garde sa vitesse : pas d'accrochage forcé (`scroll-snap mandatory`) sur des sections, pas de molette détournée. Lenis ou un lissage seulement si la personne le demande, jamais au téléphone.
- Mouvement lié au doigt : `linear`, ou une courbe douce dans les images clés. Pas de rebond, pas de retard.
- L'objet qui fait le passage sort vite et revient vite : jamais un quart de la scène devant un aplat vide, surtout au téléphone.
- Trois profondeurs suffisent : décor à 0,4, sujet à 1, premier plan à 1,2 fois la vitesse.
- `transform`, `opacity`, `clip-path`. Pas de flou, pas d'ombre animée, pas de `background-size`.
- Changement de couleur de fond : court (8 % de la scène), avec le texte qui bascule au même instant, sinon il devient illisible au milieu.
- Remonter doit être aussi beau que descendre, et un lien vers `#section` doit arriver sur un plan lisible.
- Un titre qui change d'état (« en vrac », puis « rangé ») bascule quand l'action est finie, pas au milieu. L'ancien mot en `aria-hidden`.
- Au téléphone : **redessiner le sens du geste**. Une déchirure verticale devient horizontale, un trajet de côté devient plus court, l'objet se recentre. Total collé sous 5 écrans pour toute la page d'un commerce.

## D'une page à l'autre
Même site, deux pages, aucun script :
```css
@view-transition { navigation: auto; }
.vedette { view-transition-name: vedette; }                       /* même nom sur la vignette et sur la grande image */
::view-transition-group(vedette) { animation-duration: 450ms; animation-timing-function: cubic-bezier(.77, 0, .175, 1); }
::view-transition-old(root), ::view-transition-new(root) { animation-duration: 220ms; }
@media (prefers-reduced-motion: reduce) { @view-transition { navigation: none; } }
```
Un nom ne sert qu'une fois par page : dans une liste, un nom par élément. Chrome et Safari 18.2 ; Firefox en partie, ailleurs la page change normalement, rien ne casse. Dans une même page : `document.startViewTransition(() => changer())`, avec un test d'existence.

## GSAP ou CSS ?
CSS pour tout ce qui précède. GSAP ScrollTrigger quand la chronologie dépend de mesures ou de texte découpé lettre par lettre ; gratuit, y compris pour un client. Pièges : `animation.md`.

## Vérifier
1. `node $S/scripts/web-check.mjs index.html --scenes` : chaque scène à 5, 25, 40, 60 et 97 % de sa longueur, ordinateur et téléphone (15 secondes). Chaque arrêt doit faire une belle image : c'est là que les gens s'arrêtent.
2. `web-check.mjs` : lecture sans JS, animations réduites, fluidité, contenu coupé dans une section collée. Une petite bande de texte qui dépasse au départ se voit là, pas sur les photos.
3. `?secours` : même résultat. Remonter. Faire défiler très vite. Lien direct vers une section. Dans un script d'essai, couper `scroll-behavior: smooth`, il fausse les positions.
