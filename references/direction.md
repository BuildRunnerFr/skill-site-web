# Direction : que la page ne ressemble qu'à son sujet

## Partir du sujet
Lister dix choses concrètes de son monde : matières, outils, gestes, papiers, bruits, mots du métier. La signature, la palette et la composition sortent de cette liste. « Moderne et épuré » ne sort de rien.

**Une seule signature**, que quelqu'un pourrait raconter après : « le site où on coupe le bruit avec un interrupteur ». Tout le reste se tait autour. Le mieux : un geste de la personne qui démontre le produit. Ensuite une image forte, ensuite une typographie forte.

L'écran d'accueil montre la chose la plus caractéristique, et répond en cinq secondes : c'est quoi, pour qui, je fais quoi.

## La façon de faire
Graphisme de `exemple/talon/` et `exemple/passages/`. `exemple/horloge/` applique la même méthode à un sujet opposé. Point de départ de toute page de présentation (lancement, portfolio, lieu, commerce, événement), sauf charte existante ou demande contraire. **Les scènes au défilement de ces exemples n'en font pas partie : sur demande seulement** (`SKILL.md`).

**Ce qui se garde d'un site à l'autre**
- **La page est l'objet.** Elle ne montre pas un carnet à souches dans un cadre : elle est le carnet. Une image fixe suffit : perforations, talon à gauche, lignes à remplir.
- **De grands aplats francs**, bord à bord. Chaque couleur a un rôle qu'on peut dire (rose = ce qui reste chez toi, jaune = le comptable). Pas de dégradé, de halo ni de carte flottante.
- **Un titre énorme et court**, 3 à 7 mots, qui parle comme la personne. Une phrase dessous, un bouton. Rien d'autre, sauf pour un commerce : « ouvert ou fermé » et « Appeler » dans l'en-tête, prix juste dessous.
- **Des dessins faits pour cette page**, en CSS ou SVG, formes simples et détails exacts : les perforations, le ticket avec ses vrais montants, l'ordre des fenêtres allumées.
- **Des coupes nettes** entre les sections : une couleur s'arrête, l'autre commence, et la composition change.
- **Le mouvement répond à la personne** (envoyer, ouvrir, choisir) et fait l'action du sujet : chez Talon, le formulaire se déchire à l'envoi ; ailleurs, trouver la réponse propre au sujet. Rien ne bouge juste parce qu'on descend.

**Ce qui se réinvente à chaque fois** : l'objet, les couleurs, la police, la composition d'accueil, la réponse au geste. Deux sites faits ainsi ne se ressemblent pas. **Varier aussi l'ossature.** Talon et l'horloge ouvrent toutes deux sur un objet qui s'ouvre, une écriture qui se pose, et le geste rejoué à l'envoi. Pour le site suivant, une autre entrée : un lieu vu d'un point fixe, un mot qui remplit l'écran, une collection étalée, une chose à manipuler, une question posée. Avant de coder, comparer aux exemples : mêmes couleurs, même police, même geste d'ouverture ou même place du titre sans raison tirée du sujet, revoir la direction. Sinon cette façon de faire devient à son tour un gabarit.

Application, tableau de bord, boutique, blog : garder les aplats, les mots justes et les détails exacts, en plus discret.

## Ce que chaque type de site doit réussir
| Site | L'essentiel | Le piège |
|---|---|---|
| Artisan, commerce, resto | dans cet ordre au téléphone : ouvert ou fermé maintenant, l'action (appeler, réserver), prix, puis adresse et horaires complets juste dessous | un grand récit avant l'info |
| Produit, lancement | voir le produit en grand, comprendre la différence | des chiffres inventés |
| Boutique | trouver, comparer, payer sans surprise | animations entre l'envie et le panier |
| Portfolio | les travaux d'abord, peu nombreux | l'interface plus voyante que les travaux |
| Blog, presse | lire longtemps sans fatigue | tout ce qui flotte |
| Application, tableau de bord | densité, repères stables, vitesse | des animations sur des gestes faits 50 fois par jour |

Commerce ouvert à des heures fixes : calculer « ouvert, ferme à 18 h 30 » avec `Intl.DateTimeFormat` et `timeZone: 'Europe/Paris'`, prévoir pause de midi, jours fériés, jour fermé choisi dans un formulaire. Les horaires complets restent écrits dans la page, même sans JS.

Pas de photo : dessiner l'objet du métier en SVG, simple et juste (proportions prises sur un vrai modèle, deux épaisseurs de trait, une couleur), et le rendre utile, par exemple choisir la pièce à réparer sur le dessin. Mieux qu'une photo générique, mieux que des icônes.

## Ce qui trahit une page générée
À n'employer que si le sujet le demande vraiment :
- fond crème, titre à empattements, accent terre cuite ; ou presque noir avec un seul accent fluo (si la personne le demande : le garder, mais avec une vraie teinte de nuit, de grands blocs de la secondaire et une composition tirée du sujet) ; ou faux journal à filets fins ;
- dégradé violet-bleu, halo flou, verre dépoli ;
- petit intitulé en capitales espacées au-dessus de chaque titre ; un seul mot du titre en italique ou en couleur ;
- trois cartes identiques avec icône, titre, deux lignes ; même arrondi et même ombre partout ;
- 01 / 02 / 03 sur des choses qui n'ont pas d'ordre ; « → » au bout de chaque bouton ; textes « A · B · C » ;
- chaque section qui apparaît en montant ; chaque carte qui se soulève au survol ;
- rangée de gros chiffres, faux logos clients, faux avis ;
- **le gabarit des sites d'outils pour IA**, vu presque à l'identique sur 8 bibliothèques de composants sur 10 fin 2026 : fond noir, titre centré de graisse moyenne, deux lignes grises dessous, deux boutons pilule (un plein, un discret), pastille d'annonce au-dessus, rangée de logos gris « Utilisé par », grille de cartes arrondies ;
- orbe lumineux, globe en points, fond en shader, bande de logos qui défile, texte qui sort du flou mot par mot, quand ils ne disent rien du sujet.

**Encombrement** : par écran, une idée, une action principale, trois tailles de texte au plus. Pour chaque élément : si je l'enlève, qu'est-ce que la personne ne comprend plus ? Rien : l'enlever. Pastilles, sous-titres qui répètent le titre, icônes décoratives et bandeaux partent en premier.

Test : cacher le logo. Si la page pouvait vendre un concurrent ou un logiciel de paie, revoir la direction.

## Le tempérament
Une phrase : « ce site a le caractère de… » (un lieu, une personne, un objet réel). Puis choisir **un** tempérament ; il décide tout le reste, et ce qui n'en vient pas s'enlève.

| Tempérament | Pour | Composition et lettres | Couleur | Mouvement (passages et scènes : seulement si demandés) |
|---|---|---|---|---|
| Franc | artisan, resto, association | gros mots, aplats, tout au bord | 2 ou 3 teintes pures, en grandes surfaces | coupes nettes, un passage tiré d'un objet |
| Calme | hôtel, soin, architecte | une chose par écran, beaucoup d'air | tons de la matière réelle | lent, rare : même cadre, lames |
| Joueur | café, enfant, événement | objets dessinés, tailles inattendues | contrastes gais, une couleur par section | fil conducteur, réponses vives au geste |
| Précis | outil, technique, bel objet | alignements visibles, vraies mesures | neutre exact et un accent | l'objet s'ouvre, tourne, se démontre |
| Éditorial | presse, livre, musée | colonnes, écarts d'échelle énormes | une couverture ou une affiche du sujet, pas du crème | presque rien : feuilles, coupes |
| Intense | musique, sport, lancement | la lettre remplit l'écran | une couleur qui sature tout | dépli, lettre-porte, enchaînements rapides |

Choisir d'après ce que la page doit faire sentir, pas d'après le métier : la colonne « Pour » donne des habitudes, pas une règle.

Le caractère vient de décisions qu'on n'oserait pas pour quelqu'un d'autre : un mot du métier en très grand, un dessin fait pour ce sujet, une couleur prise sur un objet réel, une phrase que seul ce client peut dire. Il ne vient pas d'un effet ajouté.

## Le rythme de la page
Alterner : plein écran, calme, dense, calme. Deux sections voisines n'ont pas la même composition. Dire une chose par section, puis couper les sections qui répètent.

## Avant de construire
Comparer deux ou trois compositions en croquis de texte (dix lignes chacune), garder la moins attendue qui reste claire. À la fin, enlever un ornement.

S'inspirer d'un site aimé : reprendre sa logique (rythme, densité, contraste), jamais son logo, ses textes, ses images ou sa mise en page à l'identique.
