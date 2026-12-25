import pup from 'puppeteer-core'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
(await import('node:fs')).mkdirSync('essais', { recursive: true });
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.woff2':'font/woff2'};
const s=http.createServer((q,r)=>{const f='.'+q.url.split('?')[0];if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':T[path.extname(f)]});r.end(fs.readFileSync(f))}).listen(0);await new Promise(r=>s.once('listening',r));
const n=await pup.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'}),W=t=>new Promise(r=>setTimeout(r,t)),ok=(k,c)=>console.log(c?'ok    ':'ECHEC ',k);
const U=`http://127.0.0.1:${s.address().port}/index.html`;
for(const [w,h] of [[1440,900],[390,844],[375,553]]){const p=await n.newPage();p.on('pageerror',e=>console.log('ECHEC erreur',e.message));await p.setViewport({width:w,height:h,isMobile:w<700,hasTouch:w<700});await p.goto(U);await W(300);const E=f=>p.evaluate(f);
 await E(()=>{document.documentElement.style.scrollBehavior='auto'});
 await p.click('#accueil .rubis');await W(300);ok(w+' bouton rubis mène au devis',await E(()=>Math.abs(document.querySelector('#devis').getBoundingClientRect().top)<4));
 await p.focus('[name=objet]');await p.keyboard.press('ArrowRight');ok('flèche choisit la montre de poche',await E(()=>document.forms[0].elements.objet.value==='montre de poche'));
 const essai=async(v,re)=>{await E(()=>{document.querySelector('#mail').value=''});if(v)await p.type('#mail',v);await p.focus('#mail');await p.keyboard.press('Enter');await W(60);const t=await E(()=>document.querySelector('#e-mail').textContent);ok(`mail « ${v} » -> ${t||'accepté'}`,re.test(t))};
 await essai('',/Écrivez/);ok('focus sur le nom vide',await E(()=>document.activeElement.id==='nom'));if(w>700)await (await p.$('#depot')).screenshot({path:'essais/erreurs.png'});
 await p.type('#nom',w>700?'Jeanne':'María José de la Cruz y Fernández');await essai('jeanne',/@/);await essai('jeanne@truc',/fin/);await essai('bartholomew.fitzgerald@northwind-industries-holdings.example.com',/^$/);
 await W(350);if(w>700)await p.screenshot({path:'essais/recu-milieu.png'});await W(900);ok('confirmation visible, focus dessus, rien dans l’adresse',await E(()=>document.activeElement.id==='recu'&&getComputedStyle(document.querySelector('#recu')).visibility==='visible'&&!location.search));
 ok('ne déborde pas',await E(()=>document.documentElement.scrollWidth<=innerWidth));await p.screenshot({path:`essais/recu-${w}.png`});
 await E(()=>document.querySelector('.etagere').scrollIntoView({block:'center'}));await W(2600);
 ok('aiguilles des 4 objets à l’heure du visiteur',await E(()=>{const t=new Date(),m=t.getMinutes(),A=[...document.querySelectorAll('.aig')];return A.length===8&&A.every(e=>{const M=new DOMMatrix(getComputedStyle(e).transform),a=(Math.atan2(M.b,M.a)*180/Math.PI+360)%360,v=e.classList.contains('minutes')?m*6:(t.getHours()%12)*30+m/2,d=Math.abs(a-v)%360;return Math.min(d,360-d)<7})}));await p.close()}
// secours = même image que le natif
for(const [sel,k] of [['#accueil',.42],['#accueil',.7],['#arret',.4],['#arret',.7]]){const v=[];for(const q of ['','?secours']){const p=await n.newPage();await p.setViewport({width:1440,height:900});await p.goto(U+q);await p.evaluate((sel,k)=>{document.documentElement.style.scrollBehavior='auto';const e=document.querySelector(sel);scrollTo(0,e.offsetTop+(e.offsetHeight-innerHeight)*k)},sel,k);await W(300);v.push(await p.evaluate(sel=>[...document.querySelectorAll(sel+' :is(.dedans,.mien i,.pendule,.tourne)')].map(e=>{const c=getComputedStyle(e);return c.transform+c.clipPath}).join().replace(/-?\d+\.?\d*(e-?\d+)?/g,x=>Math.round(x*20)/20),sel));await p.close()}ok(`secours identique ${sel} ${k}`,v[0]===v[1]);if(v[0]!==v[1])console.log(v[0].slice(0,300),'\n',v[1].slice(0,300))}
await Promise.race([n.close(),W(1500)]);process.exit(0);
