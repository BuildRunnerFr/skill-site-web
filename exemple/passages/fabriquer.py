# Écrit index.html : les dessins répétitifs (fenêtres, lames, quartiers) sont calculés ici.
import math, random
random.seed(4)
def immeuble(nuit):
    W, H, o = 620, 900, []
    mur, ombre, vitre = ('#1c2648', '#151d3a', '#26335f') if nuit else ('#f2efe6', '#c4bdac', '#8fa3a8')
    o.append(f'<path fill="{ombre}" d="M430 60h150v840H430z"/><path fill="{mur}" d="M40 60h390v840H40z"/>')
    random.seed(9)
    for r in range(9):
        for c in range(4):
            al = random.random() < .46; f = random.choice(['#ffd36b', '#ffb84d', '#ffe6a6']) if nuit and al else vitre
            x, y = 72 + c * 88, 100 + r * 88
            o.append(f'<path fill="{f}" d="M{x} {y}h58v52h-58z"/>')
            if c in (1, 2): o.append(f'<path fill="{ombre}" d="M{x-10} {y+52}h78v7h-78z"/>')
    for r in range(9):
        al = random.random() < .35; f = '#ffb84d' if nuit and al else ('#1f2a50' if nuit else '#a59d8a')
        o.append(f'<path fill="{f}" d="M470 {100+r*88}h26v52h-26zM520 {100+r*88}h26v52h-26z"/>')
    return f'<svg class="immeuble" viewBox="0 0 {W} {H}" aria-hidden="true">{"".join(o)}</svg>'
def octo(r, tour):
    return ', '.join(f'calc(50% + {r*math.cos(math.radians(45*k+tour)):.2f}vmax) calc(50% + {r*math.sin(math.radians(45*k+tour)):.2f}vmax)' for k in range(8))
iris = f'@keyframes iris {{ from {{ clip-path: polygon({octo(0,0)}); }} 35% {{ clip-path: polygon({octo(9,24)}); }} to {{ clip-path: polygon({octo(82,66)}); }} }}'
lames8 = ''.join(f'<path d="M200 200 L{200+92*math.cos(math.radians(a)):.1f} {200+92*math.sin(math.radians(a)):.1f} A92 92 0 0 1 {200+92*math.cos(math.radians(a+45)):.1f} {200+92*math.sin(math.radians(a+45)):.1f} Z" fill="{"#241d10" if i%2 else "#332a18"}"/>' for i, a in enumerate(range(0, 360, 45)))
crans = ''.join(f'<path d="M198 14h4v22h-4z" transform="rotate({a} 200 200)"/>' for a in range(0, 360, 6))
objectif = f'<svg class="objectif m" viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="194" fill="#1b1406"/><g fill="#6b5a34">{crans}</g><circle cx="200" cy="200" r="154" fill="#2b2110"/><circle cx="200" cy="200" r="126" fill="#0c0903"/><circle cx="200" cy="200" r="104" fill="#e6a417"/><circle cx="200" cy="200" r="99" fill="#0c0903"/>{lames8}</svg>'
montagne = '<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><circle cx="905" cy="170" r="74" fill="#fff6d8"/><path fill="#8fc0d6" d="M0 560 210 380l130 90 220-240 190 210 160-120 230 220 200-170 260 210v360H0z"/><path fill="#fff" d="m560 230-86 94 60 22 34-30 52 44 38-26z"/><path fill="#3f7f9c" d="M0 690 260 500l180 130 250-190 260 220 230-150 420 220v170H0z"/><path fill="#fff" d="m690 440-92 70 58 12 40-22 46 34 40-8z"/><path fill="#123c4e" d="M0 800 340 660l300 110 330-130 280 120 350-100v240H0z"/></svg>'
mer = '<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path fill="#ffd9a8" d="M0 0h1600v430H0z"/><circle cx="700" cy="350" r="120" fill="#ff7a4a"/><path fill="#0a7f9c" d="M0 430h1600v470H0z"/><g fill="#ff9d6b">' + ''.join(f'<path d="M{700-w} {452+i*34}h{2*w}v{9}H{700-w}z"/>' for i, w in enumerate([128, 104, 116, 78, 92, 54, 66, 34, 40, 18])) + '</g><path fill="#fff" d="M950 452l0-122 74 122z"/><path fill="#fff" d="M940 452v-92l-44 92z"/><path fill="#0b3a4a" d="M880 460h162l-22 26h-116z"/></svg>'
def relief(cl, larg, haut, pas, amp, coul, g):
    random.seed(g); x, y, pts = 0, haut * .55, []
    while x <= larg + pas:
        t = x / larg; pts.append(f'{x:.0f} {haut*(.86-.62*t) + random.uniform(-amp, amp):.0f}'); x += pas
    return f'<svg class="relief {cl} m" viewBox="0 0 {larg} {haut}" preserveAspectRatio="none" aria-hidden="true"><path fill="{coul}" d="M0 {haut} L{" L".join(pts)} L{larg} {haut}z"/></svg>'
quart = ''.join(f'<path d="M50 47 L{50+41*math.cos(math.radians(a-15)):.1f} {50+41*math.sin(math.radians(a-15)):.1f} A41 41 0 0 1 {50+41*math.cos(math.radians(a+15)):.1f} {50+41*math.sin(math.radians(a+15)):.1f} Z" transform="rotate(0 50 50)"/>' for a in range(0, 360, 40))
blob = 'M50 6C66 2 82 12 88 28s12 24 4 42-24 22-40 24-34-2-42-18S2 46 10 30 34 10 50 6z'
def livre(i, t, a, f, c, r, x, d): return f'<article class="livre m" style="--i:{i};--r:{r}deg;--x:{x}vw;background:{f};color:{c}"><svg viewBox="0 0 300 400" preserveAspectRatio="none" aria-hidden="true">{d}</svg><h2>{t}</h2><p>{a}</p></article>'
pluie = ''.join(f'<path stroke="#9fd0ff" stroke-width="3" d="M{random.randint(-20,300)} {y}l-14 46"/>' for y in range(120, 400, 9))
detour = '<path fill="none" stroke="#fff" stroke-width="16" d="M-20 380C80 380 60 250 150 250s60 110 140 90 20-160-60-160-110 40-150-10S140 60 330 90"/>'
peur = '<ellipse cx="96" cy="262" rx="44" ry="58" fill="#fff"/><ellipse cx="206" cy="262" rx="44" ry="58" fill="#fff"/><circle cx="110" cy="282" r="20" fill="#0a1a6b"/><circle cx="192" cy="282" r="20" fill="#0a1a6b"/>'
rentrer = ''.join(f'<path fill="#ffd400" d="M{24+k%4*66} {190+k//4*62}l27-22 27 22v32h-54z" opacity="{1 if k==6 else .28}"/>' for k in range(11))
fen = lambda x, n: ''.join(f'<rect x="{x+i*38}" y="34" width="26" height="24" rx="5" fill="{random.choice(["#ffd98a","#ffd98a","#4a3f63"])}"/>' for i in range(n))
train = f'<svg class="train m" viewBox="0 0 1000 120" aria-hidden="true"><path fill="#2a1f45" d="M0 104h1000v16H0z"/><g fill="#e8482e"><rect x="6" y="20" width="300" height="70" rx="12"/><rect x="314" y="20" width="300" height="70" rx="12"/><path d="M622 32a12 12 0 0 1 12-12h206c70 0 128 34 146 62 3 5 0 8-6 8H634a12 12 0 0 1-12-12z"/></g><path fill="#fff" d="M6 70h300v6H6zM314 70h300v6H314zM622 70h350l6 6H622z"/>{fen(26,7)}{fen(334,7)}{fen(644,4)}<path fill="#ffd98a" d="M852 34c40 4 72 14 92 26h-92z"/><g fill="#120b26">'+''.join(f'<circle cx="{x}" cy="94" r="12"/>' for x in (46,80,232,266,354,388,540,574,664,698,880,914))+'</g></svg>'
def fiche(n, nom, t): return f'<p class="fiche"><b>{n}</b><strong>{nom}</strong><span>{t}</span></p>'
def mot(cl, t): return f'<svg class="{cl} m" viewBox="0 0 300 70" preserveAspectRatio="none"><text x="0" y="70" textLength="300" lengthAdjust="spacingAndGlyphs">{t}</text></svg>'
N = ['Même cadre', 'L’iris', 'Les lames', 'La lettre-porte', 'La traversée', 'Le fil conducteur', 'Les feuilles', 'Le dépli']
html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Huit passages d’une section à l’autre</title>
<meta name="description" content="Huit façons de passer d’une section à la suivante en faisant défiler la page, chacune dans l’univers d’un type de site.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath fill='%23b3123a' d='M0 0h16v32H0z'/%3E%3Cpath fill='%230f3d2e' d='M16 0h16v32H16z'/%3E%3C/svg%3E">
<link rel="preload" href="police/onde.woff2" as="font" type="font/woff2" crossorigin>
<script>if(!matchMedia('(prefers-reduced-motion: reduce), (max-height: 500px)').matches)document.documentElement.classList.add('anime')</script>
<link rel="stylesheet" href="style.css"><style>{iris}</style>
</head>
<body>
<main>
<header class="entree"><h1>Passer à la suite</h1><div class="bas"><p>Huit façons d’aller d’une section à l’autre. Descends doucement, et retiens les numéros qui te plaisent.</p><ol>{''.join(f'<li><a href="#s{i+1}"><b>{i+1}</b>{x}</a></li>' for i, x in enumerate(N))}</ol></div></header>

<section class="scene" id="s1" style="--h:260"><div class="cadre"><div class="plan jour">{immeuble(0)}<h2>Le jour, des bureaux</h2></div><div class="plan nuit m">{immeuble(1)}<h2>La nuit, des gens</h2></div>{fiche(1, N[0], 'Rien ne bouge sauf l’état. Pour un avant / après : architecte, rénovation, coiffeur.')}</div></section>

<section class="scene" id="s2" style="--h:280"><div class="cadre"><div class="plan boitier">{objectif}<h2 class="m">J’attends la lumière</h2></div><div class="plan montagne m">{montagne}<h2>Puis j’ouvre</h2></div>{fiche(2, N[1], 'La suite s’ouvre depuis un objet précis. Pour un photographe, un opticien, un film.')}</div></section>

<section class="scene" id="s3" style="--h:270"><div class="cadre"><div class="plan mer">{mer}<h2>Chambre 12, côté mer</h2></div><div class="plan store">{''.join(f'<i class="lame m" style="--i:{i}"></i>' for i in range(12))}<h2 class="m">Il est dix heures, rien ne presse</h2></div>{fiche(3, N[2], 'Un vrai store qui s’ouvre. Pour un hôtel, une location, une maison.')}</div></section>

<section class="scene" id="s4" style="--h:290"><div class="cadre"><div class="plan rue"><h2 class="uvert m" style="max-width:none"><span aria-hidden="true">UVERT</span></h2></div><div class="plan anneau m"></div><div class="plan salle m"><ul class="carte"><li class="m" style="--i:0">Poireaux, œuf mollet<small>noisettes grillées</small></li><li class="m" style="--i:1">Lieu jaune, beurre blanc<small>pommes de terre au four</small></li><li class="m" style="--i:2">Riz au lait<small>caramel salé</small></li></ul></div>{fiche(4, N[3], 'On entre par une lettre du mot. Pour un restaurant, un théâtre, une boutique.')}</div></section>

<section class="scene" id="s5" style="--h:420"><div class="cadre"><div class="plan voyage m">{relief('loin', 1700, 700, 120, 80, '#ffffff2e', 3)}{relief('pres', 3000, 400, 60, 26, '#120b26', 8)}{train}<div class="bande m"><div class="arret"><h2>22 h 10, la plaine</h2><p>Le train de nuit part à l’heure. On éteint déjà dans la voiture 4.</p></div><div class="arret"><h2>3 h 40, ça monte</h2><p>Personne ne s’en rend compte, sauf les oreilles.</p></div><div class="arret"><h2>7 h 55, la neige</h2><p>Café, rideau, et la montagne juste derrière la vitre.</p></div></div></div>{fiche(5, N[4], 'On descend, la page avance de côté. Pour un trajet, une histoire, une chronologie.')}</div></section>

<section class="scene" id="s6" style="--h:420"><div class="cadre"><div class="plan aurore"><h2>Six heures, le soleil</h2></div><div class="plan assiette m"><h2>Huit heures, l’œuf</h2></div><div class="plan verger m"><h2>Midi, l’orange</h2></div><div class="rond m" aria-hidden="true"><svg class="blanc m" viewBox="0 0 100 100"><path fill="#fff" d="{blob}"/></svg><i class="m"></i><svg class="quartiers m" viewBox="0 0 100 100"><circle cx="50" cy="50" r="49" fill="#fff3d6"/><g fill="#ff9d1c">{quart}</g></svg></div>{fiche(6, N[5], 'Un seul objet traverse les sections et change de rôle. Pour une marque, un café, un produit.')}</div></section>

<section class="scene" id="s7" style="--h:460"><div class="cadre"><div class="plan table"><div class="livres">{livre(0,'La pluie en détail','Récit','#123a7a','#fff',-3,0,pluie)}{livre(1,'Manuel du détour','Essai','#ff9ec4','#14130f',4,-40,detour)}{livre(2,'Petite peur bleue','Album','#2b50ff','#fff',-2,46,peur)}{livre(3,'Onze façons de rentrer','Nouvelles','#17352a','#ffd400',3,-30,rentrer)}</div></div>{fiche(7, N[6], 'Chaque chose arrive sur la précédente. Pour un éditeur, un portfolio, un menu court.')}</div></section>

<section class="scene" id="s8" style="--h:380"><div class="cadre"><div class="plan mur"><h2 class="mots" style="max-width:none" aria-label="Cours, respire, recommence">{mot('w1','COURS')}{mot('w2','RESPIRE')}{mot('w3','RECOMMENCE')}</h2></div>{fiche(8, N[7], 'Aucune image, les mots font tout. Pour le sport, la musique, un lancement.')}</div></section>

<footer class="fin"><h2>Et souvent, rien</h2><p>Entre toutes ces scènes, il n’y a aucun effet : une couleur s’arrête, l’autre commence. Un site réussi utilise un ou deux passages forts, et des coupes nettes partout ailleurs.</p><small>Textes et lieux inventés, dessins faits pour cette page. Police Bricolage Grotesque, <a href="police/OFL.txt">licence libre OFL</a>.</small></footer>
</main>
<script src="page.js"></script>
</body>
</html>'''
open('index.html', 'w').write(html); print(len(html))
