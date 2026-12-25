// 1. Secours du défilement pour les navigateurs sans animation-timeline (repris de site-web/exemple/passages). ?secours force ce mode.
const racine = document.documentElement, calme = matchMedia('(prefers-reduced-motion: reduce), (max-height: 500px)'), forcer = location.search.includes('secours');
const natif = CSS.supports('(animation-timeline: view()) and (animation-range: contain)') && !forcer;
if (forcer) document.head.append(Object.assign(document.createElement('style'), { textContent: '.anime .m{animation-timeline:auto!important;animation-duration:1s!important;animation-play-state:paused!important;animation-range:normal!important}' }));
const scenes = [...document.querySelectorAll('.scene')].map((s) => ({ s })); let prevu = false;
const nombre = (c, k, d) => { const v = c.getPropertyValue(k).trim(); return v ? (v.startsWith('calc') ? Function('return ' + v.slice(4))() : +v) : d; };
const caler = () => {
  prevu = false; if (calme.matches) return;
  for (const o of scenes) {
    const r = o.s.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight))) * 100;
    o.a ??= [...o.s.querySelectorAll('.m')].map((e) => { const c = getComputedStyle(e); return [e.getAnimations()[0], nombre(c, '--de', 0), nombre(c, '--a', 100)]; });
    for (const [a, de, fin] of o.a) if (a) a.currentTime = Math.min(1, Math.max(0, (p - de) / (fin - de))) * 1000;
  }
};
const demander = () => { if (!prevu) { prevu = true; requestAnimationFrame(caler); } };
if (!natif) { addEventListener('scroll', demander, { passive: true }); addEventListener('resize', demander); caler(); }
calme.addEventListener('change', () => { racine.classList.toggle('anime', !calme.matches); scenes.forEach((o) => delete o.a); if (!natif) demander(); });

// Écran très bas (téléphone couché, zoom 200 %) : une scène collée couperait le bouton, la page reprend sa version empilée.

// 2. L'essai : la feuille se déchire, le talon garde le nom. Rien n'est envoyé.
const f = document.querySelector('#formulaire'), carnet = document.querySelector('#carnet'), fait = document.querySelector('#fait'), nom = document.querySelector('#t-nom');
f.hidden = false;
const regles = { prenom: (v) => (v ? '' : 'Écris ton prénom.'), mail: (v) => (!v ? 'Écris ton adresse mail.' : !v.includes('@') ? 'Ajoute un @ à l’adresse.' : /^\S+@\S+\.\S{2,}$/.test(v) ? '' : 'Complète la fin de l’adresse, comme nom@exemple.fr.') };
const verifier = (c) => { const m = regles[c.name](c.value.trim()); document.querySelector('#e-' + c.name).textContent = m; m ? c.setAttribute('aria-invalid', 'true') : c.removeAttribute('aria-invalid'); return !m; };
for (const c of [f.prenom, f.mail]) c.addEventListener('input', () => { if (c.hasAttribute('aria-invalid')) verifier(c); });
f.prenom.addEventListener('input', () => { nom.textContent = f.prenom.value.trim(); });
f.addEventListener('submit', (e) => {
  e.preventDefault(); if (carnet.classList.contains('parti')) return;
  const faux = [f.prenom, f.mail].filter((c) => !verifier(c)); if (faux.length) return faux[0].focus();
  const t = document.createElement('strong'); t.textContent = `Essai gratuit prêt, ${f.prenom.value.trim()}.`;
  const p = document.createElement('p'); p.textContent = 'En vrai, le lien de l’application partirait à ton adresse. Ici c’est une démonstration : rien n’a été envoyé.';
  fait.replaceChildren(t, p); carnet.classList.add('parti'); fait.focus({ preventScroll: true });
});
