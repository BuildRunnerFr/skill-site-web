# D'où vient ce skill

Condensé fin 2026 à partir de projets ouverts, réécrit avec d'autres mots. Contradictions tranchées, promotions retirées.

| Source | Licence | Ce qui en vient |
|---|---|---|
| emilkowalski/skills | MIT, © 2026 Emil Kowalski | quand animer, courbes, durées, rôles dans un groupe, vitesse, défauts du téléphone, cas limites, causes des sauts de page |
| jakubkrehel/skills | MIT, © 2026 Jakub Krehel | espaces, typographie, couleurs, contraste, ombres, accès, textes d'interface, ralenti |
| Jakubantalik/transitions.dev | licence propre : usage libre dans tout projet, republication de la collection interdite ; outils MIT | index des recettes et ordres de grandeur ; aucune recette recopiée |
| ibelick/ui-skills | MIT, © 2026 Julien Thibeaut | aide-mémoire « playbook », adresse du catalogue |
| LottieFiles/motion-design-skill, greensock/gsap-skills | MIT, © 2025 LottieFiles, © 2026 GreenSock | durées d'interface, règles GSAP |
| skill `frontend-design` d'Anthropic | Apache-2.0 | principe « partir du sujet, une seule audace », traits des pages générées |

Tranché : pression à .97 (Emil .97, Jakub .96) ; rebond 0 dans l'interface (Jakub 0, Emil 0,1-0,3, Transitions.dev plus) ; décalage 30-80 ms dans l'interface, 100 ms à l'accueil.
Exemple `exemple/onde/` : marque et produit fictifs, images rendues sous Blender, police Bricolage Grotesque (OFL, texte joint).

## Défilement et caractère
Dix sites visités (horizonx.so, affectui.com, libraries.dev, bencho.dev, boardui.com, beui.dev, transitions.dev, uiarc.dev, kobra.systems, evilcharts.com). Aucun code repris. Ils ont servi à remplir le tableau « où chercher un morceau » et à décrire le gabarit à éviter. HorizonX (abonnement) et Kobra (licence à acheter) ne sont pas dans le tableau.
Le mécanisme de défilement est écrit ici, d'après la documentation de Chrome (défilement, transitions entre pages) et de WebKit ; versions des navigateurs : ces pages et InfoQ pour Firefox 159. Licence GSAP lue sur gsap.com. Les huit scènes et leurs dessins sont originaux. `exemple/talon/` est un premier essai du skill ; marque, commerces et prix inventés, police Bricolage Grotesque (OFL). `exemple/horloge/` : second essai, personne, adresse, prix et délais inventés, polices Commissioner et La Belle Aurore (OFL, licences jointes).

Musique de `exemple/onde/` : générée avec ACE Music v1 Flash. Elle n'est pas sous la licence MIT du reste. L'éditeur du modèle ne revendique aucun droit sur les sons produits (article 6.2 de sa [licence communautaire](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE)), mais il interdit de s'en servir pour entraîner une autre IA (article 5.3) et impose sa charte d'usage (annexe A). Le seuil de 500 000 $ de revenus annuels (article 4.2) vise ceux qui font tourner le modèle, pas ceux qui réutilisent ce fichier.
