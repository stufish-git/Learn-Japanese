// Service worker: keeps the app and its audio on the phone so it works offline.
const CORE = 'jp-core-v57';      // the app itself: page, icons, track lists, word audio
const MEDIA = 'jp-media-v10';       // phrase and session audio (filled on use or by "Save for offline")
const CORE_FILES = ['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png',
  'apple-touch-icon.png', 'learn/tracks.json', 'learn-m/tracks.json',
  'course/lesson1.tl.json?v=2', 'course/lesson2.tl.json?v=2', 'course/lesson3.tl.json?v=1',
  'course/lesson4.tl.json?v=1', 'course/lesson5.tl.json?v=1', 'course/lesson6.tl.json?v=1'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CORE).then(c => c.addAll(CORE_FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('jp-') && k !== CORE && k !== MEDIA).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Audio players ask for byte ranges; build a 206 answer from the saved file so playback and seeking work offline.
async function ranged(req, res) {
  const range = req.headers.get('range');
  if (!range || !res) return res;
  const buf = await res.arrayBuffer();
  const m = /bytes=(\d*)-(\d*)/.exec(range) || [];
  const start = m[1] ? +m[1] : 0, end = m[2] ? Math.min(+m[2], buf.byteLength - 1) : buf.byteLength - 1;
  return new Response(buf.slice(start, end + 1), {status: 206, headers: {
    'Content-Type': res.headers.get('Content-Type') || 'audio/mpeg',
    'Content-Range': `bytes ${start}-${end}/${buf.byteLength}`, 'Content-Length': String(end - start + 1), 'Accept-Ranges': 'bytes'}});
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Google Fonts: use the saved copy if there is one, otherwise fetch and save it.
  if (/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) {
    e.respondWith(caches.open(CORE).then(async c => (await c.match(req)) ||
      fetch(req).then(r => { c.put(req, r.clone()); return r; }).catch(() => Response.error())));
    return;
  }
  if (url.origin !== location.origin) return;
  if (req.mode === 'navigate') {   // the page: network first so updates arrive, saved copy when offline
    e.respondWith(fetch(req).then(r => { caches.open(CORE).then(c => c.put('index.html', r.clone())); return r; })
      .catch(() => caches.match('index.html')));
    return;
  }
  const key = url.pathname + url.search;   // audio addresses carry ?v=N, so a new version is always fetched fresh
  e.respondWith((async () => {
    const hit = await caches.match(key);
    if (hit) return ranged(req, hit);
    if (url.pathname.endsWith('.mp3') || url.pathname.endsWith('.json')) {   // fetch the whole file once, save it, then answer the range
      try {
        const full = await fetch(key);
        if (full.ok) { (await caches.open(MEDIA)).put(key, full.clone()); return ranged(req, full); }
        return full;
      } catch (err) { return Response.error(); }
    }
    return fetch(req).catch(() => Response.error());
  })());
});
