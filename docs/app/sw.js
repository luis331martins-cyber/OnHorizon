/* Guarda só os ficheiros da app, para abrir sem rede. As definições vão sempre à conta. */
const VERSAO="ondash-v1",FICHEIROS=["./","sinc.js?v=0","desenho.js?v=0","app.js?v=0","saira.woff2","icone.png"].map(x=>x.replace("v=0","v="+"v1".slice(1)));
self.addEventListener("install",e=>e.waitUntil(caches.open(VERSAO).then(c=>c.addAll(FICHEIROS.map(u=>new Request(u,{cache:"reload"})))).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith("ondash-")&&k!==VERSAO)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener("fetch",e=>{
  if(e.request.method!=="GET"||new URL(e.request.url).origin!==location.origin)return;
  const pagina=e.request.mode==="navigate";
  e.respondWith((async()=>{const c=await caches.open(VERSAO);
    try{const r=await fetch(e.request,{cache:"no-cache"});if(r.ok)e.waitUntil(c.put(pagina?"./":e.request,r.clone()));return r}
    catch(x){return await c.match(pagina?"./":e.request,{ignoreSearch:true})||Response.error()}})())});
