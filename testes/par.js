/* Carro e iPhone juntos, contra os emuladores do Firebase (auth 9099, firestore 8080). Uso: node testes/par.js [pasta das imagens] */
const{chromium,devices}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),assert=require('assert');
const DEST=process.env.DESTINO||'Rua Augusta 10, "Lisboa" <b>',R=path.join(__dirname,'..'),O=process.argv[2];
const APPS=[['Alô','pt.contactos.carro/.Principal'],['Chrome','com.android.chrome/.Main'],['Norteo','pt.rumo.app/.Principal'],['OnAir','pt.onair.radio/.Principal'],['Spotify','com.spotify.music/.Main'],['Waze','com.waze/.Main'],['YouTube','com.google.android.youtube/.Home']];
(async()=>{
const srv=http.createServer((q,r)=>{let p=decodeURI(q.url.split('?')[0]);const m={html:'text/html',js:'text/javascript',png:'image/png',woff2:'font/woff2'};
  let f=p.startsWith('/carro/icon/')?R+'/docs/app/icone.png':p.startsWith('/carro/')?R+'/assets/'+p.slice(7):R+'/docs/'+p.slice(1);if(f.endsWith('/'))f+='index.html';
  fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'Content-Type':f.includes('icon/')?'image/png':m[f.split('.').pop()]||'text/plain'});r.end(d)})}).listen(8123);
const b=await chromium.launch(),erros=[],bases=()=>{window.BASES={auth:'http://127.0.0.1:9099/identitytoolkit.googleapis.com',token:'http://127.0.0.1:9099/securetoken.googleapis.com',dados:'http://127.0.0.1:8080'}};
const cc=await b.newContext({viewport:{width:1920,height:720},bypassCSP:true}),ci=await b.newContext({...devices['iPhone 13'],bypassCSP:true});
for(const c of [cc,ci]){await c.addInitScript(bases);c.on('page',p=>{p.on('pageerror',e=>erros.push(e.message));p.on('console',m=>m.type()=='error'&&!/404/.test(m.text())&&erros.push(m.text()))})}
await cc.addInitScript(a=>{window.Rumo={apps:()=>JSON.stringify(a),state:()=>JSON.stringify({listener:true,notif:0,gps:true,net:'Wi-Fi'}),diag:()=>'[]',media(){},sys(){},launch(){},destino(...a){window.foi=a},limite(l){window.lm=l},weather(){},resetTrip(){}}},APPS);
cc.setDefaultTimeout(8000);ci.setDefaultTimeout(8000);const carro=await cc.newPage(),tel=await ci.newPage(),U='http://localhost:8123/';
await carro.goto(U+'carro/index.html');await tel.goto(U+'app/');
const nome='teste'+Date.now(),ok=t=>console.log('ok  '+t),foto=async(p,n)=>O&&p.screenshot({path:`${O}/${n}.png`});
const val=p=>p.evaluate(()=>JSON.parse(JSON.stringify(valores()))),espera=async(p,f,arg)=>p.waitForFunction(f,arg,{timeout:15000,polling:200});
await foto(tel,'t0');
// senha errada
await tel.fill('#nome',nome);await tel.fill('#senha','errada1');await tel.click('#ok');await espera(tel,()=>/não estão certos/.test(document.getElementById('aviso').textContent));ok('palavra-passe errada explicada');
await tel.fill('#senha','segredo1');await tel.click('#nova');await tel.waitForSelector('#dentro:not([hidden])');await espera(tel,()=>/Falta entrar/.test(document.getElementById('estado').textContent));ok('conta criada no iPhone');
await tel.click('[data-t="a"]');assert(/Falta ligar o carro/.test(await tel.textContent('#corpo')));
// o iPhone muda antes de o carro entrar
await tel.click('[data-t="b"]');await tel.click('[data-o="3"]');await espera(tel,()=>!Sinc.pendente());
// carro entra
await carro.evaluate(()=>{act('p:y')});await foto(carro,'c1');await carro.click('[data-k="conta"]');await foto(carro,'c2');
await carro.fill('#conta-cn',nome);await carro.fill('#conta-cp','segredo1');await carro.click('#conta-c3');await espera(carro,()=>Sinc.ler('apps',''));
let v=await val(carro);assert.equal(v.fundo,'mar');assert.equal(v.atalhos[0][0],APPS[3][1]);await foto(carro,'c3');ok('carro recebeu o fundo e manteve os seus atalhos');
await carro.click('#conta-c0');await carro.evaluate(()=>act('close'));await carro.evaluate(()=>draw());
// iPhone vê o carro
await tel.evaluate(()=>Sinc.correr());await espera(tel,()=>apps.length==7&&slots);await espera(tel,()=>/está atualizado/.test(document.getElementById('estado').textContent));ok('iPhone recebeu 7 apps e a confirmação');
await tel.click('[data-t="a"]');await foto(tel,'t1');
await tel.click('[data-x="01"]');await foto(tel,'t2');await tel.click('[data-e="6"]');
await tel.click('[data-t="c"]');await tel.click('[data-o="1"]');await foto(tel,'t3');
await tel.click('[data-t="l"]');await tel.click('[data-o="0"]');await foto(tel,'t4');
// ao mesmo tempo o carro passa a dia
await carro.evaluate(()=>act('day'));
await espera(tel,()=>!Sinc.pendente());await espera(carro,()=>!Sinc.pendente());
await carro.evaluate(()=>Sinc.correr());await tel.evaluate(()=>Sinc.correr());await carro.waitForTimeout(1500);
v=await val(carro);const w=await val(tel);assert.deepEqual(v,w);assert.equal(v.cor,'Azul');assert.equal(v.dia,true);assert.equal(v.centro,'mar');assert.equal(v.marca,'Mercedes-Benz');assert.equal(v.atalhos[0][1],APPS[5][1]);ok('mudanças simultâneas dos dois lados ficaram todas');
// foto
const g=await b.newPage({viewport:{width:2400,height:1800}});await g.setContent('<body style="margin:0;background:conic-gradient(red,gold,lime,blue,red)"><svg width=2400 height=1800><filter id=f><feTurbulence baseFrequency=.6 /></filter><rect width=2400 height=1800 filter=url(#f) opacity=.5 /></svg>');const fo=await g.screenshot({type:'png'});
await tel.click('[data-t="b"]');await tel.setInputFiles('#ph',{name:'a.png',mimeType:'image/png',buffer:fo});await espera(tel,()=>st.b==7&&!Sinc.pendente());
await carro.evaluate(()=>Sinc.correr());await espera(carro,()=>st.b==7&&foto.length>1000);assert.equal(await carro.evaluate(()=>foto),await tel.evaluate(()=>foto));ok('foto de '+(fo.length/1e6).toFixed(1)+' MB chegou ao carro com '+((await tel.evaluate(()=>foto.length))/1e3|0)+' kB');
await foto(carro,'c4');await foto(tel,'t5');await tel.click('[data-t="s"]');await foto(tel,'t6');await tel.click('[data-t="m"]');await foto(tel,'t7');await tel.click('#definir');await foto(tel,'t8');await tel.click('#voltar');
// o que a 1.6 junta no iPhone: ecrãs guardados, definições do carro e destinos
await tel.click('[data-t="c"]');await tel.click('[data-o="1"]');tel.once('dialog',d=>d.accept('Viagem'));await tel.click('[data-t="g"]');await tel.click('#gecra');await tel.waitForSelector('[data-p="0"]');await foto(tel,'n1');const antes=await val(tel);
await tel.click('[data-t="c"]');await tel.click('[data-o="4"]');await tel.click('[data-t="s"]');await tel.click('[data-o="3"]');await tel.click('[data-t="g"]');await tel.click('[data-p="0"]');assert.deepEqual(await val(tel),antes);ok('ecrã guardado e aplicado de novo');
await tel.click('[data-z="c"]');await tel.click('[data-l="90"]');await tel.click('[data-x="90"]');await tel.click('[data-e="4"]');await tel.click('[data-v="6"]');await foto(tel,'n2');
await tel.click('[data-z="d"]');await tel.fill('#dq',DEST);await tel.press('#dq','Enter');await espera(tel,()=>!Sinc.pendente());await foto(tel,'n3');
await carro.evaluate(()=>Sinc.correr());await espera(carro,()=>!document.getElementById('dest').hidden);v=await carro.evaluate(()=>[lim,lm,arr,esc0.join(),document.getElementById('dest-t').textContent]);assert.deepEqual(v,[90,90,APPS[3][1],APPS[6][1],DEST]);ok('carro recebeu o limite, a app de arranque, a escondida e o destino');
await foto(carro,'n4');await carro.click('#dest-s');assert.deepEqual(await carro.evaluate(()=>foi),[DEST,'com.waze']);assert(!await carro.isVisible('#dest'));
await tel.evaluate(()=>Sinc.correr());await espera(tel,()=>/Já chegou ao carro/.test(document.getElementById('corpo').textContent));
await carro.evaluate(()=>{act('p:y');act('z:lim')});await carro.evaluate(()=>act('close'));await espera(carro,()=>!Sinc.pendente());await tel.evaluate(()=>Sinc.correr());await espera(tel,()=>lim==100);await tel.click('[data-z="a"]');ok('Ir abre a navegação, e o que muda no carro volta ao iPhone');
// onde ficou o carro
await tel.click('[data-z="c"]');await tel.evaluate(()=>Sinc.correr());await espera(tel,()=>lug===true&&/Aparece aqui depois/.test(document.getElementById('corpo').textContent));
await cc.setOffline(true);await carro.evaluate(()=>onParou(38.7112345678,-9.1398765432,7.6,Date.now()-140*6e4));await carro.waitForTimeout(700);assert(await carro.evaluate(()=>!!lugP));await cc.setOffline(false);await espera(carro,()=>!lugP);
await tel.evaluate(()=>Sinc.correr());await espera(tel,()=>/há 2 h 20 min/.test(document.getElementById('corpo').textContent));await foto(tel,'lugar');
assert.equal(await tel.getAttribute('#corpo a.b','href'),'https://maps.apple.com/?daddr=38.711235,-9.139877&dirflg=w');ok('o iPhone mostra onde ficou o carro, mesmo que o rádio estivesse sem internet');
tel.once('dialog',d=>d.accept());await tel.click('#lugnao');await espera(tel,()=>!Sinc.pendente());await carro.evaluate(()=>Sinc.correr());await espera(carro,()=>lug===false&&!lugP);await carro.evaluate(()=>onParou(1,1,1,Date.now()));assert(await carro.evaluate(()=>!lugP));assert.deepEqual(await tel.evaluate(()=>Sinc.buscar('ondash-lugar')),{lugar:null});ok('desligar no iPhone apaga o sítio e o rádio deixa de o guardar');
await carro.evaluate(()=>conta());await foto(carro,'lugc');await carro.click('#conta-lug');await espera(carro,()=>lug&&!lugP);await carro.click('#conta-c0');await espera(carro,()=>!Sinc.pendente());await tel.evaluate(()=>Sinc.correr());await espera(tel,()=>lug===true);await tel.click('[data-z="a"]');ok('ligar no rádio volta a ligar no iPhone');
// sem rede
await ci.setOffline(true);await tel.click('[data-t="c"]');await tel.click('[data-o="3"]');await espera(tel,()=>/Sem internet/.test(document.getElementById('estado').textContent));await ci.setOffline(false);await tel.evaluate(()=>Sinc.correr());await espera(tel,()=>!Sinc.pendente());
await carro.evaluate(()=>Sinc.correr());await espera(carro,()=>st.c==3);ok('mudança feita sem rede seguiu depois');
// reabrir mantém tudo
await carro.reload();await tel.reload();assert.equal((await val(carro)).cor,'Turquesa');assert.equal((await val(tel)).cor,'Turquesa');
await tel.click('#definir');await tel.click('#sair');await tel.waitForSelector('#login:not([hidden])');ok('reabrir e terminar sessão');
const larg=await tel.evaluate(()=>document.documentElement.scrollWidth);assert(larg<=390,'largura '+larg);
const m=erros.filter(e=>!/ERR_INTERNET_DISCONNECTED|status of 400/.test(e));assert.deepEqual(m,[]);ok('sem erros de JavaScript');
await b.close();srv.close()})().catch(e=>{console.error('FALHOU',e);process.exit(1)});
