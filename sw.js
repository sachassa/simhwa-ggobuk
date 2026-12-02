/* 심화꼬북 service worker
   HTML·JSON은 항상 network-first → 홈 화면(PWA)으로 열어도 옛 index.html이 고정되지 않음.
   이미지류만 cache-first (백그라운드 갱신). 영상(mp4)은 브라우저 기본 동작에 맡김. */
var CACHE = 'simhwa-ggobuk-shell-v1';

self.addEventListener('install', function(){
  self.skipWaiting();
});

self.addEventListener('activate', function(e){
  e.waitUntil(
    caches.keys().then(function(keys){
      return Promise.all(keys.map(function(k){
        if(k !== CACHE) return caches.delete(k);
      }));
    }).then(function(){ return self.clients.claim(); })
  );
});

function netFirst(req){
  return fetch(req, { cache: 'no-store' }).then(function(res){
    if(res && res.ok){
      var copy = res.clone();
      caches.open(CACHE).then(function(c){ c.put(req, copy); });
    }
    return res;
  }).catch(function(){
    return caches.match(req).then(function(hit){
      return hit || caches.match('./');
    });
  });
}

function cacheFirst(req){
  return caches.match(req).then(function(hit){
    if(hit) return hit;
    return fetch(req).then(function(res){
      if(res && res.ok){
        var copy = res.clone();
        caches.open(CACHE).then(function(c){ c.put(req, copy); });
      }
      return res;
    });
  });
}

self.addEventListener('fetch', function(e){
  var req = e.request;
  if(req.method !== 'GET') return;
  var url = new URL(req.url);
  if(url.origin !== location.origin) return;
  var p = url.pathname;

  if(req.mode === 'navigate' || /\.(html|json)$/i.test(p) || p.endsWith('/')){
    e.respondWith(netFirst(req));
    return;
  }
  if(/\.(png|jpe?g|gif|svg|ico|webp)$/i.test(p)){
    e.respondWith(cacheFirst(req));
  }
});
