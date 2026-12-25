// 1. Secours du défilement pour les navigateurs sans animation-timeline (repris de site-web/exemple/talon). ?secours force ce mode.
const racine = document.documentElement, calme = matchMedia('(prefers-reduced-motion: reduce), (max-height: 500px)'), forcer = location.search.includes('secours');
const natif = CSS.supports('(animation-timeline: view()) and (animation-range: contain)') && !forcer;
if (forcer) document.head.append(Object.assign(document.createElement('style'), { textContent: '.anime .m{animation-timeline:auto!important;animation-duration:1s!important;animation-play-state:paused!important;animation-range:normal!important}' }));
const scenes = [...document.querySelectorAll('.scene')].map((s) => ({ s })); let prevu = false;
const nombre = (c, k, d) => { const v = c.getPropertyValue(k).trim(); return v ? +v : d; };
const caler = () => {
  prevu = false; if (calme.matches) return;
  for (const o of scenes) {
    const r = o.s.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight))) * 100;
    o.a ??= [...o.s.querySelectorAll('.m')].map((e) => { const c = getComputedStyle(e); return [e.getAnimations()[0], nombre(c, '--de', 0), nombre(c, '--a1', 100)]; });
    for (const [a, de, fin] of o.a) if (a) a.currentTime = Math.min(1, Math.max(0, (p - de) / (fin - de))) * 1000;
  }
};
const demander = () => { if (!prevu) { prevu = true; requestAnimationFrame(caler); } };
if (!natif) { addEventListener('scroll', demander, { passive: true }); addEventListener('resize', demander); caler(); }
calme.addEventListener('change', () => { racine.classList.toggle('anime', !calme.matches); scenes.forEach((o) => delete o.a); if (!natif) demander(); });

// 2. L'étagère : chaque objet est arrêté à son heure ; quand on arrive devant, les aiguilles se mettent à l'heure.
const etagere = document.querySelector('.etagere');
const alheure = () => {
  const t = new Date(), m = t.getMinutes(), h = t.getHours() % 12;
  for (const a of etagere.querySelectorAll('.aig')) { const veut = a.classList.contains('minutes') ? m * 6 : h * 30 + m / 2, a0 = parseFloat(a.style.getPropertyValue('--r')); a.style.setProperty('--r', a0 + (((veut - a0) % 360) + 360) % 360 + 'deg'); }
};
new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); alheure(); setInterval(alheure, 20000); } }, { threshold: .45 }).observe(etagere);

// 3. Ouvert ou fermé, à l'heure de Paris, jours fériés compris.
const J = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi'], semaine = [[540, 750], [840, 1080]], horaires = { 2: semaine, 3: semaine, 4: semaine, 5: semaine, 6: [[540, 750]] };
const ferie = (d) => {   // d : date en UTC ; Pâques par la formule de Meeus
  const y = d.getUTCFullYear(), a = y % 19, b = Math.floor(y / 100), c = y % 100, h = (19 * a + b - (b >> 2) - Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3) + 15) % 30, l = (32 + 2 * (b % 4) + 2 * (c >> 2) - h - (c % 4)) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451), n = h + l - 7 * m + 114;
  const ecart = Math.round((d - Date.UTC(y, Math.floor(n / 31) - 1, (n % 31) + 1)) / 864e5);
  return [1, 39, 50].includes(ecart) || ['1-1', '1-5', '8-5', '14-7', '15-8', '1-11', '11-11', '25-12'].includes(`${d.getUTCDate()}-${d.getUTCMonth() + 1}`);
};
const heure = (m) => `${Math.floor(m / 60)}\u00a0h${m % 60 ? '\u00a0' + m % 60 : ''}`;
const statut = (t = new Date()) => {
  const p = Object.fromEntries(new Intl.DateTimeFormat('fr-FR', { timeZone: 'Europe/Paris', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(t).map((x) => [x.type, +x.value])), min = p.hour * 60 + p.minute;
  for (let i = 0; i < 12; i++) {
    const d = new Date(Date.UTC(p.year, p.month - 1, p.day + i)), plages = ferie(d) ? [] : horaires[d.getUTCDay()] || [];
    for (const [a, b] of plages) { if (!i && min >= b) continue; if (!i && min >= a) return `Ouvert, ferme à ${heure(b)}`; return `Fermé, ouvre ${i === 0 ? '' : i === 1 ? 'demain ' : J[d.getUTCDay()] + ' '}à ${heure(a)}`; }
  }
};
const dire = document.querySelector('#maintenant'); dire.textContent = statut(); dire.hidden = false; document.querySelector('#etat').innerHTML = statut().split(',')[0] + '<span>, horaires</span>';

// 4. Le devis : le couvercle se referme sur la demande. Rien n'est envoyé.
const f = document.querySelector('#formulaire'), depot = document.querySelector('#depot'), recu = document.querySelector('#recu');
f.hidden = false;
const regles = { nom: (v) => (v ? '' : 'Écrivez votre nom.'), mail: (v) => (!v ? 'Écrivez votre adresse mail.' : !v.includes('@') ? 'Ajoutez un @ à l’adresse.' : /^\S+@\S+\.\S{2,}$/.test(v) ? '' : 'Complétez la fin de l’adresse, comme nom@exemple.fr.') };
const champs = [f.elements.nom, f.elements.mail];
const verifier = (c) => { const m = regles[c.name](c.value.trim()); document.querySelector('#e-' + c.name).textContent = m; m ? c.setAttribute('aria-invalid', 'true') : c.removeAttribute('aria-invalid'); return !m; };
for (const c of champs) c.addEventListener('input', () => { if (c.hasAttribute('aria-invalid')) verifier(c); });
f.addEventListener('submit', (e) => {
  e.preventDefault(); if (depot.classList.contains('clos')) return;
  const faux = champs.filter((c) => !verifier(c)); if (faux.length) return faux[0].focus();
  const t = document.createElement('strong'); t.textContent = `Devis demandé, ${f.elements.nom.value.trim()}.`;
  const p = document.createElement('p'); p.textContent = `En vrai, je vous répondrais sous deux jours pour fixer un moment et ouvrir votre ${f.elements.objet.value} devant vous. Ici c’est une démonstration\u00a0: rien n’a été envoyé.`;
  recu.replaceChildren(t, p); depot.classList.add('clos'); recu.focus({ preventScroll: true });
  if (innerWidth <= 760) recu.scrollIntoView({ block: 'center' });
});
