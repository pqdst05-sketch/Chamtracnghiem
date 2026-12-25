/* Service worker: lưu sẵn ứng dụng để chạy offline. Khi cập nhật ứng dụng, đổi VER để máy nạp bản mới. */
const VER='cham-tn-2026-12-23-v85';
const FILES=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./lib/opencv.js','./lib/xlsx.full.min.js','./lib/jspdf.umd.min.js','./lib/jszip.min.js','./lib/qrcode.js','./lib/jsqr.js','./lib/pdf.min.js','./lib/pdf.worker.min.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(VER).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==VER).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request).catch(()=>caches.match('./index.html'))))});
