// Onde. Tout ce qui suit améliore une page déjà lisible sans JavaScript.
// Script classique et <audio> plutôt que module et fetch : la page marche aussi ouverte d'un double-clic, sans serveur.
const $ = (s) => document.querySelector(s), racine = document.documentElement, calme = matchMedia('(prefers-reduced-motion: reduce)'), haut = matchMedia('(max-aspect-ratio: 5/8)');

/* ---------- 1. l'interrupteur : bruit -> silence */
{
  const zone = $('#accueil'), monde = $('.monde'), inter = $('#inter'), son = $('#son'); let silence = false, vBruit, vCalme, iCalme;
  $('#commande').hidden = false;
  const sobre = () => calme.matches || navigator.connection?.saveData;
  const poser = () => {                                            // vidéos ajoutées après l'image fixe : le texte et l'image n'attendent jamais
    monde.querySelectorAll('.ajout').forEach((e) => e.remove()); vBruit = vCalme = null; const f = haut.matches ? '-haut' : '';
    iCalme = Object.assign(new Image(), { className: 'plan calme ajout', alt: '', width: haut.matches ? 900 : 1920, height: haut.matches ? 1600 : 1080, src: `img/calme${f}.webp` }); monde.append(iCalme);
    if (!sobre()) {
      const v = (nom, boucle, c) => { const e = document.createElement('video'); Object.assign(e, { muted: true, playsInline: true, loop: boucle, preload: 'auto', src: `video/${nom}${f}.mp4`, className: `plan ajout ${c}` }); e.setAttribute('playsinline', ''); monde.append(e); return e; };
      vBruit = v('bruit', true, 'calme'); vBruit.addEventListener('playing', () => vBruit?.classList.add('vu'), { once: true }); vCalme = v('calme', false, 'calme'); if (!silence) vBruit.play().catch(() => {});
    }
    montrer(true);
  };
  const montrer = (direct) => {
    zone.classList.toggle('silence', silence); inter.setAttribute('aria-checked', silence);
    if (!vCalme) return iCalme.classList.toggle('vu', silence);
    if (!silence) { vBruit.play().catch(() => {}); vCalme.classList.remove('vu'); iCalme.classList.remove('vu'); return; }
    if (direct) return iCalme.classList.add('vu');
    const v = vCalme, repli = () => { if (silence && v === vCalme) iCalme.classList.add('vu'); };          // vidéo refusée : on montre l'image du silence
    v.currentTime = 0; v.play().then(() => { if (silence) { v.classList.add('vu'); setTimeout(() => silence && vBruit?.pause(), 160); } }, repli);
  };
  poser(); haut.addEventListener('change', poser); calme.addEventListener('change', poser);
  inter.addEventListener('click', () => { silence = !silence; montrer(); audio.regler(); });

  // Le son n'existe qu'après l'avoir demandé. Bruit fabriqué ici, musique de la pub Onde.
  const audio = {
    actif: false, visible: true,
    preparer() {
      const c = this.c = new (window.AudioContext || window.webkitAudioContext)(), n = c.sampleRate * 4, b = c.createBuffer(1, n, c.sampleRate), d = b.getChannelData(0); let x = 0;
      for (let i = 0; i < n; i++) { x = (x + .02 * (Math.random() * 2 - 1)) / 1.02; const t = i / n * 2 * Math.PI; d[i] = x * 3.2 * (.72 + .28 * Math.sin(3 * t)) + .05 * Math.sin(220 * t * 4) * (.5 + .5 * Math.sin(5 * t)); }
      const k = c.sampleRate / 20; for (let i = 0; i < k; i++) d[i] = d[i] * i / k + d[n - 1 - (k - i)] * (1 - i / k);   // raccord de la boucle
      const s = c.createBufferSource(); s.buffer = b; s.loop = true; this.filtre = Object.assign(c.createBiquadFilter(), { type: 'lowpass' }); this.filtre.frequency.value = 2400; this.gBruit = c.createGain(); this.gBruit.gain.value = 0; this.maitre = c.createGain();
      s.connect(this.filtre).connect(this.gBruit).connect(this.maitre); this.maitre.connect(c.destination); s.start();
      this.mus = new Audio('video/musique.m4a'); this.mus.volume = .8;
    },
    regler() {
      const c = this.c; if (!c) return; const t = c.currentTime, on = this.actif && this.visible && !document.hidden; this.maitre.gain.setTargetAtTime(on ? 1 : 0, t, .06);
      this.filtre.frequency.setTargetAtTime(silence ? 130 : 2400, t, .09); this.gBruit.gain.setTargetAtTime(silence ? .03 : .3, t, .07); clearTimeout(this.att);
      const cle = on && silence; if (!cle) this.mus.pause(); else if (!this.cle) this.att = setTimeout(() => { this.mus.currentTime = 0; this.mus.play().catch(() => {}); }, 900); this.cle = cle;
    },
  };
  son.addEventListener('click', () => { audio.actif = !audio.actif; son.setAttribute('aria-pressed', audio.actif); if (audio.actif && !audio.c) audio.preparer(); audio.c?.resume(); audio.regler(); });
  document.addEventListener('visibilitychange', () => audio.regler());
  new IntersectionObserver(([e]) => { audio.visible = e.isIntersecting; audio.regler(); if (vBruit) (e.isIntersecting && !silence) ? vBruit.play().catch(() => {}) : vBruit.pause(); }, { threshold: .15 }).observe(zone);
}

/* ---------- 2. l'onde à l'envers */
{
  const r = $('#retour'), sortie = $('#reste'), P = { b: $('#o-bruit'), i: $('#o-inverse'), r: $('#o-reste') };
  const S = [[5, .5, 34], [9, 2.1, 20], [14, 4.4, 13], [23, 1.2, 7]], X = Array.from({ length: 301 }, (_, i) => i / 300);
  const onde = (x, ph) => S.reduce((s, [k, a, h]) => s + h * Math.sin(k * 2 * Math.PI * x + a + ph), 0), trace = (f) => 'M' + X.map((x) => `${(x * 1200).toFixed(0)} ${(150 + f(x)).toFixed(1)}`).join('L');
  const dessiner = () => { const v = r.value / 100, ph = v * Math.PI, reste = Math.round(100 * Math.cos(ph / 2)); P.b.setAttribute('d', trace((x) => onde(x, 0))); P.i.setAttribute('d', trace((x) => onde(x, ph))); P.r.setAttribute('d', trace((x) => (onde(x, 0) + onde(x, ph)))); sortie.innerHTML = `${reste}&nbsp;%`; r.style.setProperty('--v', `calc(24px + (100% - 48px) * ${v})`); r.setAttribute('aria-valuetext', `Onde retournée à ${r.value} %, bruit restant ${reste} %`); };
  r.addEventListener('input', dessiner); dessiner();
}

/* ---------- 3. l'écouteur s'ouvre au défilement */
{
  const s = $('#dedans'), toile = $('#toile'), x = toile.getContext('2d'), N = 48, I = Array(N).fill(null); let charge = false, visible = false, vu = 0, der = -1, id = 0;
  const cible = () => { const b = s.getBoundingClientRect(), c = b.height - innerHeight; return Math.max(0, Math.min(1, -b.top / c / .8)); };   // ouvert à 80 %, le temps de lire
  const proche = (k) => { for (let d = 0; d < N; d++) for (const j of [k - d, k + d]) if (I[j]) return j; return -1; };
  const tour = () => { id = 0; const c = cible(); vu += (c - vu) * .22; if (Math.abs(c - vu) < .002) vu = c; const j = proche(Math.round(vu * (N - 1))); if (j >= 0 && j !== der) { x.clearRect(0, 0, 900, 1300); x.drawImage(I[j], 0, 0); der = j; } s.classList.toggle('ouvert', vu > .9); if (visible && vu !== c) demander(); };
  const demander = () => { id ||= requestAnimationFrame(tour); };
  const charger = async () => { if (charge) return; charge = true; const ordre = [0, 47, 24, 12, 36, ...Array(N).keys()]; const un = async () => { for (let k; (k = ordre.shift()) !== undefined;) if (!I[k]) try { const m = new Image(); m.src = `img/ouvre/${String(k).padStart(2, '0')}.webp`; await m.decode(); I[k] = m; if (visible) demander(); } catch {} }; await Promise.all([un(), un(), un(), un(), un(), un()]); };
  const regler = () => { s.classList.toggle('anime', !calme.matches); if (!calme.matches) demander(); }; regler(); calme.addEventListener('change', regler);
  new IntersectionObserver(([e]) => { if (e.isIntersecting && !calme.matches) charger(); }, { rootMargin: '60% 0px' }).observe(s);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) demander(); }).observe(s);
  addEventListener('scroll', () => visible && demander(), { passive: true }); addEventListener('resize', demander);
}

/* ---------- 4. couleurs et réservation */
{
  const s = $('#couleurs'), d = $('#resa'), f = $('#f-resa'), mail = $('#mail'), err = $('#e-mail'), nom = () => $('#f-couleur input:checked').parentElement.textContent.trim();
  const choisir = () => { const v = $('#f-couleur input:checked').value; s.dataset.finition = v; s.querySelectorAll('.scene img').forEach((i) => { const on = i.dataset.f === v; i.classList.toggle('vu', on); i.setAttribute('aria-hidden', !on); }); $('#r-couleur').textContent = nom(); };
  $('#f-couleur').addEventListener('change', choisir); choisir();
  $('#ouvrir').addEventListener('click', () => { $('#etape-form').hidden = false; $('#etape-ok').hidden = true; d.setAttribute('aria-labelledby', 't-resa'); d.showModal(); (matchMedia('(pointer: fine)').matches ? mail : $('#t-resa')).focus(); });
  $('#fermer').addEventListener('click', () => d.close()); $('#fin').addEventListener('click', () => d.close());
  let sur; d.addEventListener('pointerdown', (e) => { sur = e.target === d; }); d.addEventListener('click', (e) => { if (e.target === d && sur) d.close(); });
  const faute = () => { const v = mail.value.trim(); return !v ? 'Écris ton adresse mail pour réserver.' : !v.includes('@') ? 'Il manque le @ dans l’adresse.' : !/^\S+@\S+\.\S{2,}$/.test(v) ? 'Vérifie la fin de l’adresse, après le @.' : ''; };
  const montrer = (m) => { err.textContent = m; m ? mail.setAttribute('aria-invalid', 'true') : mail.removeAttribute('aria-invalid'); };
  mail.addEventListener('input', () => { if (err.textContent) montrer(faute()); });
  f.addEventListener('submit', (e) => { e.preventDefault(); const m = faute(); montrer(m); if (m) return mail.focus(); $('#r-ok').textContent = `Un Onde ${nom().toLowerCase()} t’attendrait, et la confirmation partirait à ${mail.value.trim()}. Ici rien n’est envoyé : c’est une démonstration.`; $('#etape-form').hidden = true; $('#etape-ok').hidden = false; d.setAttribute('aria-labelledby', 't-ok'); $('#t-ok').focus(); f.reset(); });
}
