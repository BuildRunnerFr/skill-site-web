// Le mouvement est en CSS. Ce fichier ne sert qu'à deux choses : empiler les plans si la personne réduit les animations ou si l'écran est très bas, et secourir les navigateurs sans animation-timeline.
const racine = document.documentElement, calme = matchMedia('(prefers-reduced-motion: reduce), (max-height: 500px)');   // écran très bas (téléphone couché, zoom 200 %) : une scène collée couperait le contenu
const natif = CSS.supports('(animation-timeline: view()) and (animation-range: contain)') && !location.search.includes('secours');
if (location.search.includes('secours')) document.head.append(Object.assign(document.createElement('style'), { textContent: '.anime .m{animation-timeline:auto!important;animation-duration:1s!important;animation-play-state:paused!important;animation-range:normal!important}' }));
const scenes = [...document.querySelectorAll('.scene')]; let prevu = false;
const caler = () => { prevu = false; if (calme.matches) return;
  for (const s of scenes) { const r = s.getBoundingClientRect(); if (r.bottom < -innerHeight || r.top > innerHeight * 2) continue;
    const p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight))) * 100;
    s.anims ??= [...s.querySelectorAll('.m')].map((e) => { const c = getComputedStyle(e), n = (k, d) => { const v = c.getPropertyValue(k).trim(); if (!v) return d; const i = +c.getPropertyValue('--i') || 0; return v.startsWith('calc') ? Function('return ' + v.slice(4).replace('var(--i)', i))() : +v; }; return [e.getAnimations()[0], n('--de', 0), n('--a', 100)]; });
    for (const [a, de, fin] of s.anims) if (a) a.currentTime = Math.min(1, Math.max(0, (p - de) / (fin - de))) * 1000; } };
const demander = () => { if (!prevu) { prevu = true; requestAnimationFrame(caler); } };
if (!natif) { addEventListener('scroll', demander, { passive: true }); addEventListener('resize', demander); caler(); }
calme.addEventListener('change', () => { racine.classList.toggle('anime', !calme.matches); scenes.forEach((s) => delete s.anims); if (!natif) demander(); });
