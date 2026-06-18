/* Service worker for "Al Zubarah — A Treasure Storybook".
   Cache-first so a re-scan of the QR opens instantly and works offline.
   Bump CACHE_VERSION (and ASSET_VER in index.html) whenever assets change. */

const CACHE_VERSION = 'alzubarah-story-v5';

const ASSETS = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-512-maskable.png',
  './icons/apple-touch-180.png',
  // watercolor art
  'art/bird_fly1.png', 'art/bird_fly2.png', 'art/bird_fly3.png',
  'art/fort.png', 'art/house.png', 'art/house2.png',
  'art/palm.png', 'art/dhow.png', 'art/camel.png', 'art/pearl.png', 'art/puzzle_caravan.png',
  // Google Fonts CSS (the font files themselves are cached on first online run)
  'https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;600;700;800&family=Baloo+Bhaijaan+2:wght@500;600;700;800&family=Tajawal:wght@400;500;700&display=swap'
];

self.addEventListener('install', (e) => {
  e.waitUntil((async () => {
    const cache = await caches.open(CACHE_VERSION);
    await Promise.all(ASSETS.map(url => cache.add(url).catch(() => {})));
    self.skipWaiting();
  })());
});

self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k !== CACHE_VERSION).map(k => caches.delete(k)));
    self.clients.claim();
  })());
});

self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;

  // The page/HTML: NETWORK-FIRST so a re-deploy reaches students immediately,
  // falling back to cache only when offline.
  const isHTML = e.request.mode === 'navigate' ||
                 e.request.destination === 'document' ||
                 e.request.url.endsWith('.html') || e.request.url.endsWith('/');
  if (isHTML) {
    e.respondWith((async () => {
      try {
        const res = await fetch(e.request);
        const cache = await caches.open(CACHE_VERSION);
        cache.put(e.request, res.clone()).catch(() => {});
        return res;
      } catch {
        return (await caches.match(e.request)) || (await caches.match('./index.html')) || Response.error();
      }
    })());
    return;
  }

  // Art / icons / fonts: CACHE-FIRST for instant, offline loads.
  e.respondWith((async () => {
    const cached = await caches.match(e.request);
    if (cached) return cached;
    try {
      const res = await fetch(e.request);
      const cache = await caches.open(CACHE_VERSION);
      cache.put(e.request, res.clone()).catch(() => {});
      return res;
    } catch {
      return cached || Response.error();
    }
  })());
});
