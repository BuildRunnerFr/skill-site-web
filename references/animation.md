# Animer une page

## D'abord : est-ce que ça doit bouger ?
| Vu combien de fois ? | Décision |
|---|---|
| cent fois par jour, raccourci clavier | rien |
| des dizaines de fois (survol, liste, onglets) | presque rien, ≤ 150 ms, couleur ou opacité |
| de temps en temps (fenêtre, menu, message) | animation normale |
| une fois (accueil, réussite, découverte) | là se dépense l'audace |

Puis nommer le rôle : **réponse** à un geste, **origine** (d'où ça vient), **état** qui change, **éviter un saut**, **expliquer**. Pas de rôle : pas d'animation. Dire « ça ne devrait pas bouger » est une bonne réponse.

**Par défaut, rien n'est lié au défilement** : ni scène, ni apparition des sections. Le mouvement sert les réponses aux gestes et, au plus, une entrée courte de l'accueil. Scènes et passages entre sections : seulement si la personne en demande, `defilement.md`.

## Valeurs
```css
:root {
  --sortie: cubic-bezier(.22, 1, .36, 1);      /* entrer, sortir, répondre */
  --trajet: cubic-bezier(.77, 0, .175, 1);     /* déjà à l'écran et se déplace */
  --tiroir: cubic-bezier(.32, .72, 0, 1);
}
```
| Quoi | Durée | Départ |
|---|---|---|
| pression d'un bouton | 100-160 ms | échelle .97 |
| infobulle | 125-150 | .97 |
| menu | 150-250 | .96, depuis son bouton |
| fenêtre | 250-350 | .98, depuis le centre |
| tiroir | 350-500 | sa propre largeur |
| changement de texte ou d'icône | 150-250 | 4 px, flou 2-4 px |
| accueil, récit | 500-900 | 8-16 px |

- La fermeture dure 60-75 % de l'ouverture, et bouge moins.
- Jamais `ease-in` pour répondre à quelqu'un, jamais depuis `scale(0)`, jamais `transition: all`.
- **Rebond : 0 dans l'interface.** 0,1-0,2 seulement après un geste lancé (glisser, jeter). Les avis divergent là-dessus ; c'est le choix retenu ici.
- Ce qui peut être déclenché deux fois vite : `transition`, pas `@keyframes`, pour repartir de la position actuelle.

## Plusieurs éléments ensemble
Donner un rôle à chacun : **meneur** (bouge le premier et le plus), **suite** (plus court, plus petit), **décor** (opacité seule), **fixe** (tout le reste).
- Une seule entrée par conteneur : le panneau glisse, son contenu est déjà dedans.
- Ensemble par défaut. Décalage si l'ordre a un sens : 30-80 ms, 100 ms pour l'accueil, moins de 500 ms au total, écarts qui rétrécissent.
- Ce qui part libère sa place tout de suite. Tout sort en même temps.
- Un effet secondaire se cale sur l'instant qui compte (le clic, l'impact), pas sur un délai au hasard.
- Rien ne retarde un clic : tout ce qui est visible répond.

## Outil le plus simple
`transition` → `@starting-style` pour entrer → `@keyframes` → `element.animate()` → Motion (gestes, ressorts, éléments partagés) → GSAP (longue chronologie, texte découpé). GSAP est gratuit mais sous sa propre licence.

## Vitesse
- Animer `transform` et `opacity` ; `clip-path` et petit `filter` avec modération, flou animé sous 20 px. Hauteur : accordéon seulement.
- Pendant un chargement, CSS ou `element.animate()` : le JS image par image saccade.
- Écrire `transform` sur l'élément, pas une variable CSS sur le parent d'une longue liste.
- React : jamais un `setState` par image. `will-change` seulement après avoir vu un défaut.

## Mouvement réduit
`prefers-reduced-motion: reduce` : plus de déplacement, d'échelle, de défilement lié ni de lecture automatique ; garder un fondu court et l'état final complet. Ce qui bouge seul plus de 5 s a une pause visible. Écouter le changement de réglage en JS aussi.

## GSAP : pièges vérifiés
- `scrollTrigger` sur la chronologie, pas sur un élément à l'intérieur. `scrub` ou `toggleActions`, pas les deux.
- Animer les enfants d'un élément épinglé, pas lui.
- Défilement horizontal : conteneur en `ease: "none"`.
- `ScrollTrigger.refresh()` après polices et images. Déclencheurs créés dans l'ordre de la page, sinon `refreshPriority`, le plus haut d'abord.
- `Flip` anime largeur et hauteur sauf `scale: true`. Deux `from` sur la même propriété : `immediateRender: false` sur le second.
- React : `useGSAP` avec `scope`, `contextSafe` pour les gestionnaires. SplitText : attendre les polices.

## Regarder au ralenti
```js
document.getAnimations().forEach((a) => (a.playbackRate = .1));   // juste après le geste
```
Chercher : texte qui surgit, contenu coupé, vide avant la fermeture, saut d'un pixel au début ou à la fin. Puis interrompre à mi-course et cliquer deux fois vite.
