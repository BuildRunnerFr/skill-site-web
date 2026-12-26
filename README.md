# site-web, un skill pour faire de beaux sites avec Claude

Un skill, c'est une fiche de méthode que l'IA ouvre toute seule quand elle en a besoin. Celui-ci lui apprend à faire un site qui a du caractère, qui se lit bien, qui marche sur téléphone et qui ne ressemble pas à une page générée.

Il est écrit en français et regroupe en une seule fiche les bonnes idées de plusieurs projets ouverts (liste dans `CREDITS.md`).

**[Télécharger le skill (site-web.zip, 6 Mo)](https://github.com/BuildRunnerFr/skill-site-web/releases/latest/download/site-web.zip)**

## L'installer

**Claude Code (terminal ou application)**
1. Décompresse le fichier.
2. Mets le dossier `site-web` dans `~/.claude/skills/` (crée le dossier `skills` s'il n'existe pas).
3. Ouvre une nouvelle session.

Ou en une ligne dans le terminal (Mac et Linux) :
```bash
git clone https://github.com/BuildRunnerFr/skill-site-web.git ~/.claude/skills/site-web
```

**claude.ai** : ouvre [tes skills](https://claude.ai/customize/skills/yours), clique sur **Add** puis **Upload skill** (ou **Upload plugin** si le premier n'apparaît pas), dépose le fichier `.zip` tel quel, puis active le skill. Il faut aussi que « Code execution and file creation » (parfois nommé « Create and edit files ») soit allumé dans [Settings > Capabilities](https://claude.ai/settings/capabilities). Ces noms sont ceux de la version anglaise, et ils changent parfois.

**Un autre assistant de code** : donne-lui le dossier et dis-lui de commencer par lire `SKILL.md`.

## L'utiliser
Demande ton site normalement, le skill se lance seul. Pour le forcer dans Claude Code : `/site-web`.

> Fais-moi la page d'accueil de mon café à Lyon. On vient pour les horaires, la carte et l'adresse.

> Refais cette page, elle fait générée par une IA. Garde mes couleurs.

> Fais le site de mon produit, avec des effets au scroll.

Trois conseils : dis **pour qui** est le site, dis **ce que la personne vient y faire**, et donne tes **vrais** textes, prix et horaires. Les effets au défilement ne viennent que si tu les demandes.

## Ce qu'il y a dedans
| Dossier | Contenu |
|---|---|
| `SKILL.md` | la marche à suivre, lue en premier |
| `references/` | dix fiches ouvertes seulement au besoin : direction, mise en page, couleurs, textes, animation, défilement, composants, téléphone, images, contrôle |
| `exemple/` | quatre sites complets à ouvrir dans ton navigateur (marques et personnes inventées) |
| `scripts/web-check.mjs` | un contrôle automatique : téléphone, vitesse, contraste, page sans JavaScript |

Le contrôle automatique demande Node.js, Google Chrome et le paquet `puppeteer-core` (`npm i puppeteer-core`). Sous Windows, indique où est Chrome avec la variable `CHROME`. Tout le reste marche sans rien installer.

## Droits
Libre d'usage, même pour un client (licence MIT, voir `LICENSE`). Garde les dossiers `licences/` et `CREDITS.md` si tu le repartages : ils créditent les auteurs des projets repris. Les polices des exemples sont sous licence OFL. La musique de l'exemple Onde a sa propre licence (voir `CREDITS.md`).

Fait par Ethan IA.
