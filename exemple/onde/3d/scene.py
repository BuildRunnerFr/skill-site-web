"""Pub Onde : scène Blender (Cycles). blender -b -P scene.py -- [--frames 0,20] [--scale 50] [--spp 48] [--out images]"""
import bpy, sys, math, random, os
from math import sin, cos, pi, exp
from mathutils import Matrix, Vector
A = sys.argv[sys.argv.index("--") + 1:]; opt = lambda k, d: A[A.index("--" + k) + 1] if "--" + k in A else d
HERE = os.path.dirname(os.path.abspath(__file__)); FPS, N = 30, 240
S = dict(chaos=0, chut=45, m1=75, m2=90, m3=105, vue=120, hero=165, fin=240)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
clamp = lambda x, a=0., b=1.: max(a, min(b, x)); lerp = lambda a, b, t: a + (b - a) * t
out = lambda t, p=3: 1 - (1 - clamp(t)) ** p
io = lambda t: (lambda t: t * t * (3 - 2 * t))(clamp(t))

# ---------- matières
def mat(name, color, rough=.4, metal=0., **k):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    for a, v in k.items(): b.inputs[a.replace('_', ' ')].default_value = v
    return m
def lin(h): return tuple(((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (1, 3, 5))
def bump(m, scale, force, kind='ShaderNodeTexNoise', dist=.01):
    t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); n = t.nodes.new(kind); u = t.nodes.new('ShaderNodeBump'); c = t.nodes.new('ShaderNodeTexCoord')
    n.inputs['Scale'].default_value = scale; u.inputs['Strength'].default_value = force; u.inputs['Distance'].default_value = dist
    t.links.new(c.outputs['Object'], n.inputs['Vector']); t.links.new(n.outputs['Distance' if 'Voronoi' in kind else 0], u.inputs['Height']); t.links.new(u.outputs[0], b.inputs['Normal']); return m
ROUGE = lin('#ff3a12')
graph = bump(mat('graphite', lin('#4a4d55'), .3, 1), 900, .05, dist=.002); tourne = mat('tourné', lin('#7d818b'), .24, 1, Anisotropic=.6); poli = mat('poli', lin('#d9dce2'), .07, 1)
orange = mat('orange', ROUGE, .22, 1, Coat_Weight=.6); cuir = bump(mat('cuir', lin('#141417'), .52, 0, Sheen_Weight=.25), 62, .3, 'ShaderNodeTexVoronoi', .007)
cuivre = mat('cuivre', lin('#e08a55'), .22, 1); aimant = mat('aimant', lin('#b9bdc6'), .16, 1); membrane = mat('membrane', lin('#17181c'), .33, 0, Coat_Weight=.7); tissu = bump(mat('grille', lin('#2a2b30'), .55, .6), 90, .8, 'ShaderNodeTexVoronoi', .02)
sol = mat('anneaux', (.03, .03, .035), .26, .9); solB = next(n for n in sol.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
blanc = mat('lettres', lin('#fff4ea'), .35, 0, Coat_Weight=.4)

# ---------- géométrie
def mesh(name, verts, faces, m, parent=None, angle=35):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(angle))
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(m); o.parent = parent; return o
def lathe(name, P, m, parent=None, seg=256, closed=False, angle=35):
    n = len(P); V = [(r * cos(2 * pi * j / seg), r * sin(2 * pi * j / seg), z) for j in range(seg) for r, z in P]
    F = [(j * n + i, ((j + 1) % seg) * n + i, ((j + 1) % seg) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(seg) for i in range(n if closed else n - 1)]
    return mesh(name, V, F, m, parent, angle)
def rrect(x0, x1, y0, y1, r, k=6):   # rectangle arrondi, sens direct
    r = min(r, (x1 - x0) / 2 * .999, (y1 - y0) / 2 * .999); return [(cx + r * cos(a0 + pi / 2 * i / k), cy + r * sin(a0 + pi / 2 * i / k)) for cx, cy, a0 in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi), (x1 - r, y0 + r, 1.5 * pi)) for i in range(k + 1)]
def empty(name, parent=None): o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.parent = parent; return o

casque = empty('casque'); PIECES = {}
def ecouteur(cote, parent, interieur):
    e = empty('ecouteur' + str(cote), parent); D = {}
    pl = [(.001 + .2 * i / 24, .335 + .03 * (1 - (i / 24) ** 2) * -1) for i in range(25)]                 # creux central poli
    D['coeur'] = lathe('coeur', pl, orange, e)
    pr = []
    for i in range(561): r = .205 + .575 * i / 560; w = clamp((r - .23) / .02) * clamp((.765 - r) / .02); pr.append((r, .30 + .045 * (1 - (r / .78) ** 2) - .009 * w * (1 - abs(sin(pi * (r - .23) / .0268)) ** .7)))
    D['plaque'] = lathe('plaque', pr, tourne, e, angle=80)
    D['bague'] = lathe('bague', [(r, z) for r, z in rrect(.783, .835, .22, .312, .018)], orange, e, closed=True)
    sh = [(.838, .2)] + [(.838 + .0, .285)] + [(.86 + .13 * sin(a), .16 + .13 * cos(a)) for a in [pi / 2 * i / 16 for i in range(17)]] + [(.99, .1), (.99, -.02)] + [(.93 + .06 * cos(a), -.02 - .1 * sin(a)) for a in [pi / 2 * i / 10 for i in range(1, 11)]] + [(.5, -.12)]
    D['coque'] = lathe('coque', sh, graph, e, angle=50)
    cu = [(.725 + .245 * math.copysign(abs(cos(a)) ** .75, cos(a)), -.295 + .165 * math.copysign(abs(sin(a)) ** .75, sin(a))) for a in [2 * pi * i / 48 for i in range(48)]]
    D['coussin'] = lathe('coussin', cu, cuir, e, closed=True, angle=80); D['liseré'] = lathe('liseré', rrect(.90, .955, -.15, -.125, .01), poli, e, closed=True)
    if interieur:
        D['aimant'] = lathe('aimant', rrect(.001, .36, -.02, .12, .02) , aimant, e, closed=True); D['aimant2'] = lathe('aimant2', rrect(.40, .5, -.06, .10, .02), graph, e, closed=True)
        D['bobine'] = lathe('bobine', [(.30 + .012 * abs(cos(pi * i / 6)), -.07 + .16 * i / 96) for i in range(97)], cuivre, e, angle=80)
        D['membrane'] = lathe('membrane', [(.001 + .2 * i / 12, .05 * cos(pi / 2 * i / 12) - .02) for i in range(13)] + [(.2 + .3 * i / 12, -.02 + .1 * (i / 12) ** 1.4) for i in range(1, 13)] + [(.5 + .1 * i / 12, .08 + .045 * sin(pi * i / 12)) for i in range(1, 13)] + [(.64, .08)], membrane, e, angle=60)
        D['panier'] = lathe('panier', rrect(.62, .70, .03, .1, .015), orange, e, closed=True)
        D['grille'] = lathe('grille', [(.001, -.15), (.3, -.148), (.5, -.142), (.56, -.13)], tissu, e, angle=80)
    e.scale = (1, 1, 1); PIECES[cote] = (e, D, {k: o.location.copy() for k, o in D.items()}); return e
# local z -> extérieur, local y -> haut
def orient(c): return (Matrix(((0, 0, 1), (-1, 0, 0), (0, 1, 0))) if c > 0 else Matrix(((0, 0, -1), (1, 0, 0), (0, 1, 0)))).transposed().transposed()
for c in (1, -1):
    e = ecouteur(c, casque, True); R = orient(c).to_4x4(); e.matrix_local = Matrix.Translation((c * 1.02, 0, 0)) @ Matrix.Rotation(c * math.radians(7), 4, 'Y') @ R @ Matrix.Diagonal((1, 1.14, 1, 1))
# arceau
def ruban(name, a0, a1, off, large, ep, m, bout=.0, n=160, k=6, rad=.5):
    V, F = [], []; q = None
    for i in range(n + 1):
        t = i / n; th = lerp(a0, a1, t); ex = sin(pi * t); w = large * (bout + (1 - bout) * min(1, ex * 2.2) ** .8); h = ep * (.35 + .65 * min(1, ex * 5))
        rx, rz = 1.17 + off, 1.22 + off; p = Vector((rx * cos(th), 0, 1.42 + rz * sin(th))); nrm = Vector((cos(th) / rx, 0, sin(th) / rz)).normalized()
        sec = rrect(-w / 2, w / 2, -h / 2, h / 2, min(w, h) * rad, k); q = len(sec); V += [tuple(p + Vector((0, y, 0)) + nrm * z) for y, z in sec]
    for i in range(n):
        for j in range(q): F.append((i * q + j, i * q + (j + 1) % q, (i + 1) * q + (j + 1) % q, (i + 1) * q + j))
    F += [tuple(range(q))[::-1], tuple(n * q + j for j in range(q))]; return mesh(name, V, F, m, casque, 50)
ruban('arceau', 0, pi, .02, .46, .055, graph, .45); ruban('mousse', math.radians(24), math.radians(156), -.075, .42, .15, cuir, .55, rad=.49); ruban('filet', math.radians(3), math.radians(177), .052, .10, .02, orange, .5)
for c in (1, -1):
    for nm, r, z0, z1, m in (('tige', .052, .98, 1.5, poli), ('collier', .085, 1.36, 1.52, graph), ('anneau', .089, 1.42, 1.445, orange), ('pied', .08, 1.02, 1.12, graph)):
        o = lathe(nm + str(c), [(.001, z0), (r - .01, z0), (r, z0 + .01), (r, z1 - .01), (r - .01, z1), (.001, z1)], m, casque, 64); o.location.x = c * 1.17 if nm != 'pied' else c * 1.15
# anneaux du sol
NR = 46; ANN = []
for i in range(NR):
    r0 = .25 * i; ANN.append(lathe(f'ann{i}', [(max(.001, r), z) for r, z in rrect(r0 + .012, r0 + .238, -2.2, 0, .035, 5)], sol, None, 320, True, 50))
lave = mat('lave', (0, 0, 0), 1); lb = next(n for n in lave.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); lb.inputs['Emission Color'].default_value = (*ROUGE, 1)
dessous = mesh('dessous', [(-13, -13, -.9), (13, -13, -.9), (13, 13, -.9), (-13, 13, -.9)], [(0, 1, 2, 3)], lave)
# nom
_ttf = os.path.join(HERE, 'titre.ttf'); POL = bpy.data.fonts.load(_ttf if os.path.exists(_ttf) else '<builtin>'); neon = mat('neon', (0, 0, 0), .5); nb = next(n for n in neon.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); nb.inputs['Emission Color'].default_value = (1, .93, .88, 1)
def texte(n, corps, larg, m, prof=.1, haut=1.):
    f = bpy.data.curves.new(n, 'FONT'); f.body = corps; f.font = POL; f.align_x = 'CENTER'; f.size = 1; f.extrude = prof; f.bevel_depth = .008; f.bevel_resolution = 3; f.space_character = .93; f.materials.append(m)
    o = bpy.data.objects.new(n, f); sc.collection.objects.link(o); o.rotation_euler = (pi / 2, 0, 0); bpy.context.view_layer.update(); k = larg / o.dimensions.x; o.scale = (k, k * haut, 1); return o
LET = []; x = 0
for c in 'ONDE':
    o = texte('l' + c, c, 1, blanc, .12); k = 1 / o.scale.x; o.scale = (1, 1, 1); bpy.context.view_layer.update(); LET.append([o, x, o.dimensions.x]); x += o.dimensions.x + .035
KL = 3.95 / (x - .035); LET = [(o, (a + w / 2) * KL - 3.95 / 2) for o, a, w in LET]
TX = dict(t1=texte('t1', 'TROP DE', 3.7, neon, .02, 1.1), t2=texte('t2', 'BRUIT.', 3.7, neon, .02, 1.1), t3=texte('t3', 'Chut.', 3.1, neon, .02))

# ---------- lumière
W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; bg = next(n for n in W.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0, 0, 0, 1)
def area(name, sx, sy, color=(1, 1, 1)):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.color = color; o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); return o
L = dict(haut=area('haut', 5, 5), gauche=area('gauche', .7, 7), droite=area('droite', .7, 7), balai=area('balai', .35, 6), contre=area('contre', 7, 1.2), face=area('face', 4, 4))
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.dof.use_dof = True

# ---------- mise en scène : tout est fonction de l'image f
def look(o, p, t, roll=0): p, t = Vector(p), Vector(t); q = (t - p).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); o.matrix_world = Matrix.Translation(p) @ q @ Matrix.Rotation(roll, 4, 'Z')
rnd = random.Random(4); PH = [[rnd.random() * 6.28 for _ in range(4)] for _ in range(NR)]
def beat(f): return exp(-((f - 75) % 15) / 4.2) if f >= 75 else 0
def pose(f, shot):
    H = [0.] * NR; rouge = False; lum = {k: (0, (0, 0, 5), (0, 0, 0), (1, 1, 1)) for k in L}; lv = 0; world = (.0, .0, .0); cas = Matrix.Translation((0, 0, 1.75)); expl = 0; tx = {}; nm = [(-40, 1)] * 4; ne = 0; solc = ((.03, .03, .035), .26, .9)
    t = (f - S[shot]) / FPS
    if shot == 'chaos':
        g = lerp(.75, 1.35, f / 45)
        for i in range(NR): a = PH[i]; H[i] = g * (.5 * sin(f * 1.05 + a[0] + i * .9) + .4 * sin(f * 1.73 + a[1]) + .3 * sin(f * .61 + a[2] + i * .35)) * clamp((i - 1) / 7, .12, 1) - .35
        tr = .03 * g; cas = Matrix.Translation((tr * sin(f * 2.3), tr * cos(f * 1.9), 1.52 + tr * sin(f * 2.9))) @ Matrix.Rotation(math.radians(-34 + f * .45), 4, 'Z') @ Matrix.Rotation(tr * sin(f * 2.1), 4, 'Y')
        k = out(f / 45, 1.5); p, tg, foc = (.05 * sin(f * 2.7), lerp(-11.4, -9.8, k), lerp(3.9, 3.3, k) + .04 * sin(f * 3.1)), (0, 0, 2.55), 50; ec = .55 + .45 * (sin(f * 2.2) > -.2)
        sec = lambda q: .07 * g * sin(f * 2.6 + q); tx = dict(t1=(sec(0), 1.7, 4.78 + sec(1)), t2=(sec(3), 1.7, 3.68 + sec(4))) if f >= 4 else {}; ne = 3.2 * ec
        lum.update(contre=(2600 * ec, (0, 7.5, 3.6), (0, 0, .5), ROUGE), gauche=(620, (-4.6, -3, 3.4), (0, 0, 1.6), (1, .82, .74)), droite=(700, (4.6, -1.5, 2.6), (0, 0, 1.4), ROUGE), haut=(260, (0, -2, 7), (0, 0, 1), (1, .5, .4))); roll = .022 * sin(f * 1.7); fst = 9
    elif shot == 'chut':
        for i in range(NR): d = f - 45 - i * .12; H[i] = -.05 + .12 * exp(-max(d, 0) / 3) * cos(max(d, 0) * 1.1 - i * .5) if d > 0 else .2
        cas = Matrix.Translation((0, 0, 1.48)) @ Matrix.Rotation(math.radians(-14 + t * 8), 4, 'Z'); k = t
        p, tg, foc = (0, lerp(-9.8, -9.3, k), 3.3), (0, 0, 2.55), 50; roll = 0; fst = 9; world = (.012, .012, .014); tx = dict(t3=(0, 1.7, 4.42)) if f >= 48 else {}; ne = 2.2 * out((f - 48) / 5)
        lum.update(haut=(900, (0, 1.5, 7), (0, 0, 1.2), (1, .97, .93)), gauche=(420, (-4.5, -2.5, 3), (0, 0, 1.9), (.86, .92, 1)), droite=(420, (4.5, -2.5, 3), (0, 0, 1.9), (.86, .92, 1)), face=(120, (0, -9, 5), (0, 0, 2), (1, 1, 1)))
    elif shot in ('m1', 'm2', 'm3', 'vue'):
        world = (.006, .006, .008); lv = 0; roll = 0; fst = 1.6
        for i in range(NR): H[i] = -3
        if shot == 'm1':     # sillons, la lumière balaie
            cas = Matrix.Rotation(math.radians(-90), 4, 'Z'); k = t / .5; e = out(k, 2)   # l'écouteur droit regarde la caméra (-Y)
            p, tg, foc = (lerp(.75, .5, e), lerp(-4.3, -3.7, e), lerp(.75, .5, e)), (.17, -1.2, .16), 60; roll = lerp(.34, .2, e); x = lerp(-3.2, 2.6, e)
            lum.update(balai=(520, (x, -3.6, 2.2), (0, -1.2, 0), (1, 1, 1)), contre=(160, (3, -2, 3), (0, -1, 0), ROUGE), gauche=(90, (-4, -3, -1), (0, -1, 0), (.7, .8, 1)))
        elif shot == 'm2':   # coussin et liseré, vus de l'intérieur
            e = out(t / .5, 2); cas = Matrix.Rotation(math.radians(lerp(78, 92, e)), 4, 'Z') @ Matrix.Translation((-1.02, 0, 0)); p, tg, foc = (lerp(-.5, -.9, e), -3.9, .9), (.12, -.35, .42), 56; roll = lerp(-.32, -.2, e)
            lum.update(gauche=(420, (-3.4, -2.6, 2.4), (0, 0, 0), (1, .95, .9)), contre=(520, (2.8, .5, 3), (0, 0, 0), ROUGE), haut=(420, (.6, -2.2, 4.4), (0, 0, 0), (1, 1, 1)), balai=(200, (lerp(2, -1.6, e), -3.6, 2), (0, 0, 0), (1, 1, 1)))
        elif shot == 'm3':   # arceau, tige polie
            e = out(t / .5, 2); cas = Matrix.Rotation(math.radians(lerp(-62, -48, e)), 4, 'Z'); p, tg, foc = (1.1, -4.6, lerp(1.2, 1.75, e)), (.72, -.85, lerp(1.35, 1.6, e)), 60; roll = .1
            lum.update(balai=(260, (lerp(-2, 2.4, e), -3, 3), (.6, 0, 1.6), (1, 1, 1)), droite=(260, (3.6, 1.2, 2.6), (.6, 0, 1.6), ROUGE), gauche=(160, (-3.4, 0, 2.5), (.6, 0, 1.6), (.75, .85, 1)))
        else:                # vue éclatée, axe vertical
            fr = f - 120; expl = out(fr / 13, 4) * (1 + .05 * fr / 30) if fr < 33 else lerp(1.055, 0, clamp((fr - 33) / 9) ** 3)
            cas = Matrix.Rotation(math.radians(20 + fr * 1.3), 4, 'Z') @ Matrix.Rotation(math.radians(-90), 4, 'Y') @ Matrix.Translation((-1.02, 0, 0)); cas = Matrix.Rotation(math.radians(lerp(16, 11, fr / 45)), 4, 'Y') @ cas   # +X de l'écouteur -> haut
            k = out(fr / 45, 2); p, tg, foc = (0, lerp(-9.0, -7.9, k), lerp(6.2, 5.2, k)), (.05, 0, lerp(.3, .22, k)), 50; fst = 14; roll = lerp(-.1, -.05, k); world = (.86, .82, .76); solc = ((.8, .76, .7), .5, 0.)
            for i in range(NR): H[i] = -4.5
            lum.update(gauche=(300, (-4, -2.5, 2), (0, 0, 0), (1, .97, .94)), droite=(260, (4, -1.5, 3), (0, 0, 0), ROUGE), haut=(500, (-1, -2, 6.5), (0, 0, 0), (1, 1, 1)), contre=(160, (0, 5, 3), (0, 0, 0), (1, 1, 1)))
            expl *= 1 + .09 * exp(-((fr - 15) % 15) / 4) * (15 <= fr < 33)
    else:
        rouge = True; fr = f - 165; b = beat(f); solc = (tuple(c * k for c, k in zip(ROUGE, (.62, .5, .5))), .3, 0.); world = tuple(c * k for c, k in zip(ROUGE, (.92, .8, .8)))
        for i in range(NR):
            h = 0
            for q in range(5):
                d = fr - q * 15; w = i * .25 - d * .42
                if d >= 0: h += (.75 if q == 0 else .5) * clamp(.35 + i / 9) * exp(-(w / .55) ** 2) * exp(-d / 26)
            H[i] = h - .02
        e = out(fr / 14, 4); z = lerp(4.2, 1.75, e) + .05 * b * (fr > 14); cas = Matrix.Translation((0, 0, z)) @ Matrix.Rotation(math.radians(lerp(170, -16, out(fr / 22, 3)) - fr * .42), 4, 'Z') @ Matrix.Rotation(math.radians(lerp(-14, 0, e)), 4, 'X')
        p, tg, foc = (0, lerp(-10.9, -9.75, out(fr / 75, 1.4)) + .22 * b * (fr >= 15), 3.75), (0, 0, 3.02), 50; roll = 0; fst = 14; nm = [(lerp(-1.9, 3.72, out((fr - 1 - 1.5 * j) / 12, 4)), 1.12 + (.36, .20, .42, .28)[int(j + fr // 15) % 4] * exp(-max(0, (fr % 15) - .8 * j) / 5) * (fr >= 15)) for j in range(4)]
        lum.update(haut=(1100, (-2, -2, 8.5), (0, 0, 1.5), (1, .97, .94)), gauche=(420, (-5, -4, 4), (0, 0, 2), (1, 1, 1)), droite=(420, (5, -2, 3), (0, 0, 2), (1, .92, .86)), face=(260, (0, -9, 6), (0, 0, 3), (1, 1, 1)))
    return dict(H=H, lum=lum, lv=lv, world=world, cas=cas, expl=expl, tx=tx, nm=nm, ne=ne, solc=solc, p=p, tg=tg, foc=foc, roll=roll, fst=fst, vue=shot == 'vue')
ECART = dict(coeur=2.35, plaque=1.95, bague=1.5, coque=1.0, aimant=.42, aimant2=.2, bobine=-.12, panier=-.55, membrane=-.62, grille=-1.05, liseré=-1.45, coussin=-1.75)
def applique(f, shot, key):
    P = pose(f, shot); K = lambda o, *n: [o.keyframe_insert(x, frame=key) for x in n]
    for o, h in zip(ANN, P['H']): o.location.z = h; K(o, 'location')
    for k, o in L.items():
        e, p, tg, c = P['lum'][k]; look(o, p, tg); o.data.energy = e; o.data.color = c; K(o, 'location', 'rotation_euler'); K(o.data, 'energy', 'color')
    casque.matrix_world = P['cas']; casque.rotation_mode = 'QUATERNION'; q = P['cas'].to_quaternion()
    if applique.q is not None and applique.q.dot(q) < 0: q.negate()
    applique.q = q; casque.rotation_quaternion = q; K(casque, 'location', 'rotation_quaternion')
    for c in (1, -1):
        for k, o in PIECES[c][1].items(): o.location.z = P['expl'] * ECART[k] * 1.12 if c > 0 else 0; K(o, 'location')
    dessous.location.z = -9 if P['vue'] or shot in ('m1', 'm2', 'm3') else 0; K(dessous, 'location')
    for (o, lx), (z, h) in zip(LET, P['nm']): o.location = (lx, 1.7, z); o.scale = (KL, KL * h, 1); K(o, 'location', 'scale')
    for n, o in TX.items(): o.location = P['tx'].get(n, (0, 0, -40)); K(o, 'location')
    nb.inputs['Emission Strength'].default_value = P['ne']; K(nb.inputs['Emission Strength'], 'default_value')
    look(cam, P['p'], P['tg'], P['roll']); cam.data.lens = P['foc']; cam.data.dof.focus_distance = max(.5, (Vector(P['p']) - Vector(P['tg'])).length - (.6 if shot in ('chaos', 'chut', 'hero') else 0)); cam.data.dof.aperture_fstop = P['fst'] * .1 if shot in ('m1', 'm2', 'm3') else P['fst'] * .06
    K(cam, 'location', 'rotation_euler'); K(cam.data, 'lens'); K(cam.data.dof, 'focus_distance', 'aperture_fstop')
    bg.inputs[0].default_value = (*P['world'], 1); K(bg.inputs[0], 'default_value'); lb.inputs['Emission Strength'].default_value = P['lv']; K(lb.inputs['Emission Strength'], 'default_value')
    c, r, m = P['solc']
    for n, v in (('Base Color', (*c, 1)), ('Roughness', r), ('Metallic', m)): solB.inputs[n].default_value = v; K(solB.inputs[n], 'default_value')
applique.q = None
ordre = ['chaos', 'chut', 'm1', 'm2', 'm3', 'vue', 'hero']; shot_of = lambda f: next(s for s in reversed(ordre) if f >= S[s])
frames = [int(x) for x in opt('frames', '').split(',')] if '--frames' in A else list(range(int(opt('from', 0)), int(opt('to', N))))
for f in frames: s = shot_of(f); applique(f, s, f); applique(f + .5, s, f + .5)
# visibilité : dans la vue éclatée on ne garde que l'écouteur droit
garde = {o.name for o in PIECES[1][1].values()}
fam = [o for o in bpy.data.objects if o.type == 'MESH' and (o.parent in (casque, PIECES[-1][0]))]
INTERNE = [o for c in (1, -1) for k, o in PIECES[c][1].items() if k in ('aimant', 'aimant2', 'bobine', 'membrane', 'panier')]
for f in frames:
    v = shot_of(f) == 'vue'
    for o in fam: o.hide_render = v or (shot_of(f) == 'm2' and (o.parent is PIECES[-1][0] or o.name.endswith('-1'))); o.keyframe_insert('hide_render', frame=f)
    for o in INTERNE: o.hide_render = not v or o.name not in garde; o.keyframe_insert('hide_render', frame=f)

# ---------- rendu
sc.render.engine = 'CYCLES'; cy = sc.cycles; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices(); [setattr(d, 'use', d.type == 'METAL') for d in pr.devices]; cy.device = 'GPU'
cy.samples = int(opt('spp', 48)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_use_gpu = True
cy.max_bounces = 6; cy.glossy_bounces = 4; cy.diffuse_bounces = 3; cy.sample_clamp_indirect = 6; cy.caustics_reflective = False; cy.blur_glossy = .5
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, int(opt('scale', 100)); sc.render.fps = FPS; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .5; sc.render.motion_blur_position = 'START'; sc.render.use_persistent_data = True
sc.view_settings.view_transform = opt('view', 'AgX'); sc.view_settings.look = opt('look', 'AgX - Punchy' if opt('view', 'AgX') == 'AgX' else 'None'); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
import time
d = os.path.join(HERE, opt('out', 'images')); os.makedirs(d, exist_ok=True)
for f in frames:
    p = os.path.join(d, f'{f:04d}.jpg')
    if '--resume' in A and os.path.exists(p): continue
    v = 'Khronos PBR Neutral' if shot_of(f) in ('vue', 'hero') else 'AgX'; sc.view_settings.look = 'None'; sc.view_settings.view_transform = v; sc.view_settings.look = 'AgX - Punchy' if v == 'AgX' else 'None'
    t0 = time.time(); sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True); print(f'IMAGE {f} {time.time() - t0:.1f}s', flush=True)
