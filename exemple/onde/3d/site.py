"""Images du site Onde. blender -b -P site.py -- --set bruit|calme|eclate|finitions|matieres --format large|haut [--scale 100] [--spp 32] [--only 0,20] --out dossier"""
import sys, os, time
ICI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(ICI, 'scene.py')
src = open(BASE, encoding='utf-8').read().split("applique.q = None\nordre")[0].replace('NR = 46', 'NR = 96').replace("os.path.dirname(os.path.abspath(__file__))", repr(os.path.dirname(os.path.abspath(BASE))))
exec(compile(src, BASE, 'exec')); applique.q = None
SET, FMT = opt('set', 'bruit'), opt('format', 'large'); haut = FMT == 'haut'
PALE = lin('#dfe3e8'); mix = lambda a, b, t: tuple(lerp(x, y, t) for x, y in zip(a, b))
R_SOL, R_W = tuple(c * k for c, k in zip(ROUGE, (.62, .5, .5))), tuple(c * k for c, k in zip(ROUGE, (.92, .8, .8)))
G_SOL, G_W = tuple(c * .66 for c in PALE), PALE
MATS = []
if SET in ('bruit', 'calme'):
    for i, o in enumerate(ANN):
        m = sol.copy(); o.data.materials[0] = m; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Metallic'].default_value = 0; b.inputs['Roughness'].default_value = .34; MATS.append(b.inputs['Base Color'])
rnd = random.Random(9); PH = [[rnd.random() * 6.28 for _ in range(4)] for _ in range(NR)]
LUM = dict(haut=(1100, (-2, -2, 8.5), (0, 0, 1.5), (1, .97, .94)), gauche=(420, (-5, -4, 4), (0, 0, 2), (1, 1, 1)), droite=(420, (5, -2, 3), (0, 0, 2), (1, .95, .92)), face=(260, (0, -9, 6), (0, 0, 3), (1, 1, 1)), balai=(0, (0, 0, 9), (0, 0, 0), (1, 1, 1)), contre=(0, (0, 5, 3), (0, 0, 0), (1, 1, 1)))
def etat(f, calme):
    """calme=None : boucle de 60 images ; sinon image de la mise au silence"""
    H, C = [], []; T = 2 * pi * f / 60; g = 0 if calme is None else calme
    for i in range(NR):
        a = PH[i]; n = .42 * sin(4 * T + a[0] * .35 - i * .8) + .30 * sin(7 * T + a[1]) + .2 * sin(11 * T + a[2] + i * .35); n *= clamp((i - 1) / 6, .1, 1) * .82
        k = 0 if calme is None else io((g - i * .4) / 9); r = 0 if calme is None else .16 * exp(-max(0, g - i * .4 - 6) / 5) * sin(max(0, g - i * .4 - 6) * .8) * clamp(i / 6)
        H.append(lerp(n, r, k) - .02); C.append(k)
    return H, C
def pose(f, shot):
    d = dict(H=[-40.] * NR, lum=dict(LUM), lv=0, world=G_W, cas=Matrix.Translation((0, 0, 1.75)), expl=0, tx={}, nm=[(-40, 1)] * 4, ne=0, solc=(R_SOL, .3, 0.), roll=0, fst=14, vue=False)
    if SET in ('bruit', 'calme'):
        T = 2 * pi * f / 60; g = None if SET == 'bruit' else f; d['H'], C = etat(f, g); k = 0 if g is None else io((g - 5) / 20)
        for c, inp in zip(C, MATS): inp.default_value = (*mix(R_SOL, G_SOL, c), 1); inp.keyframe_insert('default_value', frame=pose.key)
        d['world'] = mix(R_W, G_W, k); tr = .022 * (1 - k)
        d['cas'] = Matrix.Translation((tr * sin(9 * T), 0, 1.95 + tr * sin(13 * T) + .03 * sin(T) * (1 - k) - .1 * k)) @ Matrix.Rotation(math.radians(-24 + 2.2 * sin(T) * (1 - k) + 7 * k), 4, 'Z') @ Matrix.Rotation(tr * .8 * sin(11 * T), 4, 'Y')
        d['p'], d['tg'], d['foc'] = ((-1.0, -10.4, 3.5), (-1.75, 0, 1.75), 50) if not haut else ((0, -11.6, 3.7), (0, 0, 1.0), 50)
        d['fst'] = 11
    elif SET == 'eclate':
        e = f / 47; d['expl'] = io(e) * 1.02; d['cas'] = Matrix.Rotation(math.radians(lerp(16, 11, e)), 4, 'Y') @ Matrix.Rotation(math.radians(-8 + 70 * e), 4, 'Z') @ Matrix.Rotation(math.radians(-90), 4, 'Y') @ Matrix.Translation((-1.02, 0, 0))
        d['p'], d['tg'], d['foc'], d['roll'], d['fst'], d['vue'] = (0, lerp(-6.2, -7.5, io(e)), lerp(3.9, 4.6, io(e))), (.05, 0, lerp(.05, .36, io(e))), 50, -.06, 22, True; d['world'] = (.8, .82, .86)
        d['lum'].update(gauche=(320, (-4, -2.5, 2), (0, 0, 0), (1, .98, .96)), droite=(300, (4, -1.5, 3), (0, 0, 0), ROUGE), haut=(560, (-1, -2, 6.5), (0, 0, 0), (1, 1, 1)), contre=(160, (0, 5, 3), (0, 0, 0), (1, 1, 1)), face=(0, (0, -9, 6), (0, 0, 0), (1, 1, 1)))
    elif SET == 'finitions':
        d['cas'] = Matrix.Rotation(math.radians(-32), 4, 'Z'); d['p'], d['tg'], d['foc'], d['fst'] = (0, -10.2, 2.6), (0, 0, .80), 86, 30; d['world'] = (.75, .77, .8)
        d['lum'].update(droite=(620, (5, -1, 3), (0, 0, 1), (1, 1, 1)), gauche=(560, (-5, -3, 3), (0, 0, 1), (1, 1, 1)), contre=(420, (0, 5, 4), (0, 0, 1), (1, 1, 1)))
    return d
def cle(f):
    pose.key = f; applique(f, 'hero', f); pose.key = f + .5; applique(f + .5, 'hero', f + .5)

sc.render.engine = 'CYCLES'; cy = sc.cycles; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices(); [setattr(d, 'use', d.type == 'METAL') for d in pr.devices]; cy.device = 'GPU'
cy.samples = int(opt('spp', 32)); cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_use_gpu = True
cy.max_bounces = 6; cy.glossy_bounces = 4; cy.diffuse_bounces = 3; cy.sample_clamp_indirect = 6; cy.caustics_reflective = False; cy.blur_glossy = .5
video = SET in ('bruit', 'calme'); alpha = SET in ('eclate', 'finitions')
W_, H_ = dict(bruit=(1920, 1080), calme=(1920, 1080), eclate=(900, 1300), finitions=(1300, 1300), matieres=(1600, 1200))[SET]
if haut: W_, H_ = 900, 1600
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W_, H_, int(opt('scale', 100)); sc.render.fps = 30; sc.render.use_motion_blur = video; sc.render.motion_blur_shutter = .5; sc.render.motion_blur_position = 'START'; sc.render.use_persistent_data = True; sc.render.film_transparent = alpha
im = sc.render.image_settings; im.file_format = 'PNG' if alpha else 'JPEG'; im.color_mode = 'RGBA' if alpha else 'RGB'; im.quality = 96
sc.view_settings.view_transform = 'AgX' if SET == 'matieres' else 'Khronos PBR Neutral'; sc.view_settings.look = 'AgX - Punchy' if SET == 'matieres' else 'None'
D = os.path.abspath(os.path.join(ICI, opt('out', 'images'))); os.makedirs(D, exist_ok=True)
def rendre(nom, f):
    p = os.path.join(D, nom + ('.png' if alpha else '.jpg'))
    if '--resume' in A and os.path.exists(p): return
    t0 = time.time(); sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True); print(f'IMAGE {nom} {time.time() - t0:.1f}s', flush=True)
dessous.hide_render = True
INT = ('aimant', 'aimant2', 'bobine', 'membrane', 'panier'); droit = {o.name for o in PIECES[1][1].values()}
for c in (1, -1):
    for k, o in PIECES[c][1].items(): o.hide_render = k in INT and SET != 'eclate'
if SET == 'eclate':
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.parent in (casque, PIECES[-1][0]): o.hide_render = True
n = dict(bruit=60, calme=48, eclate=48).get(SET, 0); F = [int(x) for x in opt('only', '').split(',')] if '--only' in A else list(range(n))
if n:
    for f in F: cle(f)
    for f in F: rendre(f'{f:03d}', f)
elif SET == 'finitions':
    cle(0); bs = lambda m: next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs
    T = dict(graphite=('#4a4d55', '#7d818b', '#141417', '#ff3a12'), sel=('#e6e8ec', '#f1f2f4', '#b9bcc4', '#c9ccd3'), rouge=('#ff3a12', '#ff4a20', '#1a1012', '#e8eaee'))
    for nom, (a, b, c, d) in T.items():
        for m, h in ((graph, a), (tourne, b), (cuir, c), (orange, d)): bs(m)['Base Color'].default_value = (*lin(h), 1)
        rendre(nom, 0)
else:
    exec(compile(src.split('def pose(f, shot):')[1].split('ECART = dict')[0].join(['def pose(f, shot):', '']), 'pose', 'exec'))
    for j, (nom, f, s) in enumerate((('sillons', 86, 'm1'), ('coussin', 100, 'm2'), ('arceau', 116, 'm3'))):
        k = 1000 + j * 10; applique(f, s, k)
        for o in bpy.data.objects:
            if o.type == 'MESH' and o.parent is PIECES[-1][0]: o.hide_render = s == 'm2' or o.name.rsplit('.', 1)[0] in INT
            if o.type == 'MESH' and o.name.endswith('-1'): o.hide_render = s == 'm2'
        rendre(nom, k)
