# Couleurs, surfaces, icônes

## La règle : 60 / 30 / et une qui pète
Point de départ de toute palette, sauf charte existante ou demande contraire. Des couleurs franches, jamais tièdes.
- **60 %, la principale** : le fond. **30 %, la secondaire** : de grands blocs entiers, pas des petites touches. **1 à 10 %, l'accent** : une couleur frappante, inattendue à côté des deux autres.
- **Les deux grandes se distinguent au premier coup d'œil** : l'une claire, l'autre foncée. On doit voir où finit un bloc et où commence l'autre sans trait autour.

| Principale | Secondaire | Accent |
|---|---|---|
| noir minuit | blanc pur | vert citron |
| crème | bleu marine | corail |
| beige sable | vert forêt | violet électrique |

Exemples de rapports, pas une liste où piocher : les teintes se prennent dans le sujet (voir `direction.md`).

**Ce qui fait marcher l'accent**
- **Un seul sens par site** : « à faire maintenant » ou « regarde ici ». S'il sert aussi à décorer, il ne montre plus rien. Une ou deux taches par écran.
- **Une tache franche** vaut mieux que dix miettes : un gros bouton, une ligne pleine, un bloc. Pas de filets ni de petits textes colorés partout.
- **En fond, avec l'encre par-dessus.** Un fluo ou un citron en texte sur blanc ne se lit pas (autour de 1,2:1). Sur fond clair, une marque fluo prend un contour d'encre.
- **Le vérifier contre les deux grandes couleurs** : un violet qui pète sur le sable s'éteint sur le vert forêt. Prévoir une teinte plus claire pour ce fond-là, ou ne pas l'y mettre.
- **Rien d'autre ne crie.** Couleurs de marque (YouTube, TikTok), graphiques et photos comptent aussi. Distinguer les séries par plein / hachuré ou par les deux grandes couleurs avant d'ajouter une teinte. Rouge d'erreur et vert de succès : seulement quand il y a une erreur ou un succès.
- L'encre du texte et les photos ne comptent pas dans les 60 / 30 / 10.
- Thème sombre : échanger la principale et la secondaire, garder l'accent.

**Contrôle** : réduire une capture à 200 px de large et plisser les yeux. On doit voir deux masses et une tache, et la tache doit tomber sur l'action principale. Les pourcentages sont un repère pour l'œil, pas une mesure au pixel.

## Palette
- Une gamme neutre, une gamme d'accent, et seulement les couleurs d'état affichées (erreur, succès). Une deuxième couleur vive doit avoir un travail.
- Construire en `oklch()` : garder la teinte, faire varier la clarté, moins de couleur aux deux bouts. Un projet déjà en hexadécimal reste en hexadécimal.
- Nommer par rôle : `--fond`, `--surface`, `--encre`, `--encre-2`, `--trait`, `--accent`, `--sur-accent`. Les composants n'utilisent que ces noms.
- Une couleur = un sens dans tout le site. Un seul bouton plein par écran.
- L'erreur est à plus de 15° de teinte de l'accent. Marque rouge : l'erreur se distingue par une icône, un cadre et le texte.
- Thème sombre : une gamme à part, pas l'inverse de la claire ; accent un peu moins vif.

## Contraste : mesurer, ne pas estimer
| Quoi | Minimum |
|---|---|
| texte | 4,5:1 |
| texte ≥ 24 px, ou ≥ 18,7 px gras | 3:1 |
| bord d'un champ, icône utile, contour de focus | 3:1 |

Mesurer sur le fond réel, image comprise (`web-check.mjs` le fait, sur la zone la moins lisible). **Blanc sur orange ou rouge vif échoue presque toujours en petit** : essayer l'encre sombre, souvent plus belle. `oklch` très vif : déclarer d'abord une couleur sRGB, puis la vive dans `@media (color-gamut: p3)`.

## Surfaces
- Arrondi extérieur = arrondi intérieur + marge intérieure. Au-delà de 24 px de marge, les deux sont indépendants.
- Ombre pour ce qui flotte, trait pour ce qui sépare. Une ombre = deux ou trois couches légères, pas un gros flou gris.
- Garder `border: 1px solid transparent` sous une ombre qui sert de bord (mode contraste élevé de Windows).
- Photo : filet intérieur de 1 px noir ou blanc à 10 %, jamais teinté.
- Pas de flou plein écran derrière une fenêtre : un voile uni coûte moins et se lit mieux.
- Dégradé qui grisaille au milieu : `linear-gradient(in oklch, …)`.

## Icônes
Une seule famille. Trait de 1,5 px à côté d'un texte normal, 2 à côté d'un demi-gras. `currentColor`. Contour au repos, plein pour l'état actif. Triangle de lecture décalé de 2 px vers sa pointe. Côté icône d'un bouton : 2 px de marge en moins. Pas d'emoji à la place d'une icône.
