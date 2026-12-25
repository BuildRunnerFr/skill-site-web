---
name: site-web
description: Use when building, redesigning, fixing or reviewing a website or web interface - landing page, showcase, product page, shop, portfolio, blog, dashboard, form, menu, button, responsive or mobile layout, page animation, scroll effect, section or page transitions, scrollytelling, GSAP - or when a page looks generic, templated, AI-made, cluttered, without personality, cramped, slow, jumpy, or broken on a phone. Utiliser pour site internet, page d'accueil, page produit, boutique, maquette, front-end, refonte, formulaire, version téléphone, animation de page ou au défilement, transitions entre sections. Pas pour monter une vidéo.
---

# Site web

Un site sert à faire comprendre et à faire agir. **L'idée visuelle vient du sujet et de toi ; ce skill protège la lecture, le téléphone, la vitesse et les détails qu'on oublie.** Claude écrit déjà des pages correctes sans aide. Ce qui manque d'habitude : un point de vue, de vrais textes, des états (vide, erreur, chargement), un vrai essai sur téléphone, et de savoir ne pas animer.

**Le défilement est normal par défaut.** Pas de section collée à l'écran, pas de passage animé quand on descend. Ces scènes se font dans deux cas :
- la personne en demande (« effet au scroll », « transitions entre sections », « comme dans l’exemple Passages ») : lire `references/defilement.md` ;
- elle n'en parle pas, mais une scène ferait comprendre quelque chose qu'une image fixe ne montre pas : livrer la page sans, et proposer la scène en une phrase à la fin. La construire après son oui.

« Un beau site », « avec du caractère » ou « animé » ne suffit pas à les demander : le caractère vient du dessin, des couleurs et des mots, l'animation des réponses aux gestes.

Projet existant : ses couleurs, composants, conventions et outils passent avant toutes les valeurs d'ici. Lire deux ou trois de ses pages avant d'écrire.

## Marche à suivre

1. **Cadrer** en quatre lignes : pour qui, ce que la personne vient faire, l'action principale (une seule), ce qui est vrai et vérifiable. Un choix de forme manque : le décider et le dire. Un fait manque (horaires, prix, adresse) : ne pas l'inventer, écrire `[à compléter : …]`, sauf page de démonstration.
2. **Direction**, avant le code. Lire `references/direction.md`, en particulier « La façon de faire ». Écrire `plan.md` avec cette table remplie :

   | Décision | Choix | Pourquoi ce sujet-là, et pas un autre |
   |---|---|---|
   | Tempérament (un seul) | | |
   | Signature (une seule) | | |
   | Couleurs : principale 60 %, secondaire 30 %, accent 1-10 % et son seul rôle ; encre | | |
   | Police(s) et rôle | | |
   | Composition de l'écran d'accueil | | |
   | Défilement : normal, ou scènes demandées par la personne (citer sa demande) | | |
   | Ce qui bouge d'autre, à cause de quoi | | |
   | Ce qui ne bouge pas | | |

   Une case qui irait aussi bien à n'importe quel autre site : la refaire.
3. **Textes réels** avant la mise en page. `references/textes.md`.
4. **Construire** en HTML d'abord (lisible sans CSS ni JS), puis CSS, puis JS. Le téléphone et l'ordinateur ensemble, pas l'un après l'autre.
5. **Animer en dernier**, et seulement ce qui passe la question « pourquoi ça bouge ? ». `references/animation.md`.
6. **Contrôler** : lancer l'outil, ouvrir les images, corriger, recommencer. `references/controle.md`.

## Quelle fiche ouvrir

| Besoin | Fiche |
|---|---|
| caractère selon le type de site, éviter l'effet « fait par une IA » et l'encombrement | `references/direction.md` |
| espacements, colonnes, tailles de texte | `references/mise-en-page.md` |
| palette (règle 60 / 30 / accent), contraste, ombres, arrondis, icônes | `references/couleurs-surfaces.md` |
| titres, boutons, erreurs, français | `references/textes.md` |
| scènes au défilement, passages entre sections, **seulement si demandés** ; passage d'une page à l'autre | `references/defilement.md` |
| décider si ça bouge, durées, GSAP | `references/animation.md` |
| code prêt : menu, fenêtre, tiroir, onglets, formulaire, message | `references/composants.md` |
| téléphone, clavier, lecteur d'écran | `references/telephone-acces.md` |
| images, vidéo, 3D, polices, vitesse | `references/medias-vitesse.md` |
| vérifier, cas limites, trouver plus | `references/controle.md` |

Petit changement (un bouton, un menu) : ouvrir seulement la fiche concernée, sauter la direction.
**Référence de graphisme : `exemple/talon/`** (application, formulaire ; commencer par son `plan.md`), `exemple/horloge/` (artisane) et `exemple/passages/`. Sans vidéo ni 3D. Leurs scènes au défilement ne se reprennent que si la personne en demande.
Page produit avec vidéo et 3D : `exemple/onde/`. `plan.md` pour la réflexion, `page.js` pour l'interrupteur, le défilement et le formulaire, `3d/` et `monter.sh` à lire comme modèles pour fabriquer les images (elles sont déjà dans `img/` et `video/` ; les rendus bruts ne sont pas fournis, donc ces scripts ne se relancent pas tels quels), `parcours.mjs` pour rejouer le trajet.
De tous, reprendre la méthode et les techniques, jamais les couleurs, la police ou l'objet ; la plupart des sites n'ont besoin ni de vidéo ni de 3D.

## Outil

`$S` = le dossier de ce skill ; à lancer depuis un sous-dossier de travail (`controle/`, hors de ce qui est mis en ligne), pour que `node_modules` et les photos n'atterrissent pas dans le site.
```bash
npm i -D puppeteer-core                       # une fois ; Chrome doit être installé
node $S/scripts/web-check.mjs ../index.html   # ou une adresse http://localhost:…
node $S/scripts/web-check.mjs ../index.html --scenes   # photos de chaque scène au défilement
```

## Choix par défaut
- Une page ou un petit site : HTML, CSS et JS sans outil. Plusieurs pages de contenu : Astro. Application : ce que le projet utilise déjà, sinon React.
- Fenêtre, menu, liste déroulante : éléments natifs (`<dialog>`, `popover`, `<details>`, `<select>`) ou une bibliothèque sans style (Base UI, Radix). Jamais une `<div>` cliquable.
- Une vidéo ou une scène 3D rendue pour la page : méthode dans `medias-vitesse.md`, scène Blender complète à adapter dans `exemple/onde/3d/`.

## Fini quand
- l'outil ne sort aucun ECHEC (un faux est prouvé et signalé) et chaque ALERTE est corrigée ou expliquée ;
- les images sont ouvertes, ordinateur et téléphone, et le point le plus faible a été refait une fois ;
- la livraison dit comment la demande d'animation a été comprise, ce qui est inventé, ce qui n'a pas été essayé (vrai iPhone, lecteur d'écran), et les droits des polices et images.

Rien de mis en ligne, de payant ou d'envoyé sans accord. Sources et licences : `CREDITS.md`.
