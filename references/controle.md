# Contrôler

## Dans l'ordre
1. `node $S/scripts/web-check.mjs index.html`. ECHEC : corriger. ALERTE : corriger ou expliquer. ECHEC qui te paraît faux : le prouver par une mesure à part, le dire à la livraison, et ne pas tordre la page pour le faire taire. Une commande qui n'a aucun sens sans JS porte `data-js-seul` et reste masquée sans lui.
   L'outil ne voit que l'état de départ : le contraste des messages d'erreur, de la confirmation, des fenêtres fermées, des bordures de champ et des icônes se regarde à la main.
2. Page avec des scènes au défilement (demandées) : `--scenes`, puis ouvrir `scenes-ordinateur.png` et `scenes-telephone.png`. Dans tous les cas, ouvrir `planche-defile.png`, `planche-mobile.png`, `sans-js.png` et `largeur-1000.png`, puis l'image seule de tout ce qui semble douteux. Se demander :
   - en cinq secondes, sait-on ce que c'est et quoi faire ?
   - qu'est-ce qu'on retient ? Est-ce la signature prévue ?
   - quel est l'écran le plus faible ? **Le refaire une fois.**
   - deux sections voisines se ressemblent-elles ? Un ornement à enlever ?
3. Faire le trajet principal en vrai, souris puis clavier : ouvrir, se tromper, corriger, valider, fermer, revenir.
   Le plus sûr : un petit script Puppeteer qui rejoue ce trajet (modèle : `exemple/onde/parcours.mjs`).
4. Interrompre les animations : double clic, aller-retour rapide, défiler vite puis revenir.
5. Relire tous les textes à voix haute.

## Cas limites, avec de vraies valeurs
| Donnée | Essayer |
|---|---|
| nom | « Jo », « María José de la Cruz y Fernández », « Đặng Thị Ngọc Hân », vide |
| adresse mail | `bartholomew.fitzgerald@northwind-industries-holdings.example.com` |
| texte | un mot de 30 lettres, 2 000 caractères, un retour à la ligne, `<b>test</b>` |
| liste | 0, 1, 2, 200 éléments |
| nombre | 0, 1, 1 234 567, négatif |
| image | absente, très haute, très large |
| réseau | lent, coupé pendant l'envoi, réponse en double |

## Ce que l'outil ne voit pas
Safari et un vrai iPhone, un lecteur d'écran, la beauté, la vérité des textes.

## Aller plus loin
- Relecture stricte selon une liste publique : les « Web Interface Guidelines » de Vercel (`github.com/vercel-labs/web-interface-guidelines`).
- Sujet précis non couvert (Vue, SwiftUI, tableau complexe…) : le catalogue ui-skills.com recense environ 900 skills d'auteurs variés. Lire la fiche avant de l'appliquer, ne rien installer sans accord ; la qualité est inégale.
- Vocabulaire quand la personne décrit un effet sans son nom : « ça sort du bouton » = origine sur le déclencheur ; « ça arrive l'un après l'autre » = décalage ; « ça se transforme » = morphing ; « ça résiste au bout » = effet élastique ; « ça suit le défilement » = progression liée.
