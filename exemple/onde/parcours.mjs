// Rejoue le trajet principal : interrupteur, curseur, couleurs, réservation avec erreurs. À lancer depuis le dossier de la page.
import pup from "puppeteer-core";
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
const T = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".webp": "image/webp", ".woff2": "font/woff2" };
const s = http.createServer((q, r) => {
  const p2 = "." + q.url.split("?")[0];
  if (!fs.existsSync(p2)) {
    r.writeHead(404);
    return r.end();
  }
  r.writeHead(200, { "Content-Type": T[path.extname(p2)] || "video/mp4" });
  r.end(fs.readFileSync(p2));
}).listen(0);
await new Promise((r) => s.once("listening", r));
const n = await pup.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", headless: "new" }), p = await n.newPage(), W = (t) => new Promise((r) => setTimeout(r, t)), ok = (k, c) => console.log(c ? "ok    " : "ECHEC ", k);
p.on("pageerror", (e) => console.log("ECHEC  erreur", e.message));
await p.setViewport({ width: 1280, height: 800 });
await p.goto(`http://127.0.0.1:${s.address().port}/index.html`, { waitUntil: "load" });
await W(400);
const E = (f) => p.evaluate(f), K = async (...k) => {
  for (const x of k) await p.keyboard.press(x);
};
await p.focus("#inter");
await K("Space");
ok("interrupteur au clavier", await E(() => document.querySelector("#inter").ariaChecked === "true" && document.querySelector(".accueil").classList.contains("silence")));
await K("Space", "Space", "Space");
await W(300);
ok("trois appuis très rapides : état cohérent", await E(() => document.querySelector("#inter").ariaChecked === "false" && !document.querySelector(".accueil").classList.contains("silence")));
await p.focus("#retour");
await K("End");
ok("curseur au bout : bruit 0 %", await E(() => document.querySelector("#reste").textContent.startsWith("0")));
await K("Home");
ok("curseur au début : 100 %", await E(() => document.querySelector("#reste").textContent.startsWith("100")));
await p.focus("[value=graphite]");
await K("ArrowRight");
await W(600);
ok("couleur aux flèches", await E(() => document.querySelector("#couleurs").dataset.finition === "sel" && getComputedStyle(document.querySelector("[data-f=sel]")).opacity === "1"));
await p.focus("#ouvrir");
await K("Enter");
await W(450);
ok("fenêtre ouverte, focus dans le champ", await E(() => document.querySelector("#resa").open && document.activeElement.id === "mail"));
ok("couleur reprise", await E(() => document.querySelector("#r-couleur").textContent === "Sel"));
const env = async (v, re) => {
  await p.click("#mail", { clickCount: 3 });
  await K("Backspace");
  if (v) await p.type("#mail", v);
  await K("Enter");
  await W(60);
  const t = await E(() => document.querySelector("#e-mail").textContent);
  ok(`« ${v} » -> ${t || "accepté"}`, re.test(t));
};
await env("", /Écris/);
await env("lea", /@/);
await env("lea@truc", /fin/);
await env("bartholomew.fitzgerald@northwind-industries-holdings.example.com", /^$/);
ok("confirmation affichée et annoncée", await E(() => !document.querySelector("#etape-ok").hidden && document.activeElement.id === "t-ok"));
ok("adresse longue sans débordement", await E(() => {
  const d = document.querySelector("#resa");
  return d.scrollWidth <= d.clientWidth;
}));
await K("Escape");
await W(350);
ok("Échap ferme, focus rendu au bouton", await E(() => !document.querySelector("#resa").open && document.activeElement.id === "ouvrir"));
await p.click("#ouvrir");
await W(400);
await p.mouse.click(20, 400);
await W(350);
ok("clic à côté ferme", await E(() => !document.querySelector("#resa").open));
await Promise.race([n.close(), W(1500)]);
process.exit(0);
