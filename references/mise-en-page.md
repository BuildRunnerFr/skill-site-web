# Mise en page et typographie

Valeurs de départ, à remplacer par celles du projet s'il en a.

## Espace
- L'espace groupe d'abord, un fond ensuite, un trait en dernier. Entre deux groupes : au moins **2 fois** l'espace intérieur du groupe.
- Une échelle courte (4, 8, 12, 16, 24, 32, 48, 72, 112, 160) et peu de lignes d'alignement, partagées par toute la page.
- Une action principale par écran. Plus de trois secondaires : dans un menu.
- 12 px entre deux boutons pleins, 24 px entre deux boutons sans fond.
- Contenu caché sur le côté : laisser dépasser l'élément suivant de 16-32 px.
- Images et fonds vont jusqu'au bord ; textes et boutons restent dans les marges.

## Tenir à toutes les tailles
- Les points de rupture viennent du contenu : garder la mise en page large jusqu'à ce qu'elle casse. Composant réutilisé : `@container`.
- `grid-template-columns: minmax(0, 1fr)`, `min-width: 0` sur l'enfant qui porte du texte, `flex-shrink: 0` sur icônes et avatars.
- Jamais de hauteur fixe sur une boîte de texte : `min-height`. Jamais `width: 100vw` (barre de défilement).
- L'ordre à l'écran = l'ordre dans le HTML. Pas de `order` pour déplacer du contenu.
- En-tête collant : `scroll-padding-top` égal à sa hauteur.
- Marges logiques (`margin-inline`, `inset-inline-start`) si le site peut passer en arabe ou en hébreu.

## Texte
| Rôle | Taille | Interligne | Espacement |
|---|---|---|---|
| Très grand titre | `clamp()` entre 48 et 160 px | .9-1.05 | −.02 à −.04em |
| Titre | 28-56 px | 1.1-1.2 | −.01 à −.02em |
| Texte courant | 16-20 px | 1.5-1.6 | 0 |
| Interface | 14-16 px | 1.4 | 0 |
| Légende | 13 px, jamais sous 12 | 1.4 | 0 |

- Une ou deux familles. Deux familles proches font une erreur, deux contrastées font un choix. Une police variable bien exploitée (graisse, largeur) suffit souvent.
- 60 à 75 caractères par ligne : `max-width: 65ch`.
- Sous 18 px, graisse 400 au moins. Plus de deux lignes, interligne 1.4 au moins.
- Titres `text-wrap: balance`, paragraphes `text-wrap: pretty`.
- Chiffres qui changent ou en colonne : `font-variant-numeric: tabular-nums`.
- Tailles en `rem`, interlignes sans unité, espacement en `em`.
- `clamp()` : mélanger `rem` et `vw`, sinon le zoom du navigateur n'agrandit rien.
- Grand titre en français : tester le mot le plus long à 320 px, `overflow-wrap: break-word`, `lang="fr"` et `hyphens: auto` sur les textes étroits seulement.
- Lien souligné : `text-underline-offset: .15em`.
