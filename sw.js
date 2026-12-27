/* Norrbro sans Internet.
   La page vient du réseau quand il répond vite ; sinon, de la copie gardée ici, au bout de trois secondes au plus.
   Les setlists, boucles, samples et partitions ne passent pas par ici : ils sont déjà dans le navigateur. */
const BOITE = 'norrbro-1', PAGE = 'pupitre-ns4.html', ATTENTE = 3000;
const FICHIERS = [PAGE, 'index.html', 'manifest.webmanifest', 'icones/norrbro-192.png', 'icones/norrbro-512.png', 'icones/norrbro-masque-512.png'];
const RACINE = new URL('./', self.location).pathname;

/* va chercher un fichier en entier, le vérifie, puis remplace la copie. Une page coupée en route ou une page de connexion Wi-Fi ne la remplace jamais. */
async function prend(f) {
  const r = await fetch(RACINE + f, { cache: 'no-cache' });
  if (!r.ok || r.redirected) throw Error(f + ' : ' + r.status);
  const b = await r.blob(), type = r.headers.get('content-type') || b.type;
  if (f === PAGE && !((await b.slice(0, 2000).text()).includes('<title>Norrbro</title>') && (await b.slice(-300).text()).includes('</html>'))) throw Error('page incomplète');
  const copie = () => new Response(b, { headers: { 'content-type': type } });
  await (await caches.open(BOITE)).put(RACINE + f, copie());
  return copie();
}
const garde = async f => (await caches.open(BOITE)).match(RACINE + f);

self.addEventListener('install', e => e.waitUntil(Promise.all(FICHIERS.map(prend)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('norrbro-') && k !== BOITE) await caches.delete(k);
  await self.clients.claim();
})()));

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== self.location.origin || !u.pathname.startsWith(RACINE)) return;
  const f = u.pathname.slice(RACINE.length) || 'index.html';
  if (!FICHIERS.includes(f)) return;
  const neuf = prend(f);
  e.waitUntil(neuf.catch(() => {}));
  e.respondWith((async () => {
    const vieux = await garde(f);
    if (!vieux) return neuf;
    return Promise.race([neuf.catch(() => vieux), new Promise(ok => setTimeout(ok, ATTENTE, vieux))]);
  })());
});

/* « Mettre à jour » : toute la page est téléchargée avant d'être remplacée, sans limite de temps */
self.addEventListener('message', e => {
  if (e.data !== 'maj') return;
  e.waitUntil(prend(PAGE).then(() => e.ports[0]?.postMessage('ok'), () => e.ports[0]?.postMessage('non')));
});
