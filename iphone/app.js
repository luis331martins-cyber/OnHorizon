/* A app do iPhone: escolhe, mostra como fica e deixa na conta. O desenho vem de desenho.js, igual ao do carro. */
let carro=Sinc.ler('carro',null)||{},aba='b',zona='a',mudadoEm=Sinc.ler('mudadoEm',0);
const ICO=c=>{const x=carro.icones&&carro.icones[c];return x&&/^data:image\/png;base64,[A-Za-z0-9+\/=]+$/.test(x)?x:VAZIO},VAZIO='data:image/gif;base64,R0lGODlhAQABAAAAACw=';
const TABS=[['b','Fundo'],['m','Centro'],['l','Marca'],['s','Estilo'],['c','Cor'],['f','Letra'],['a','Atalhos'],['g','Guardados']],L={b:B,m:M,l:LG,s:S,c:C,f:LT};
// ecrãs guardados: ficam na conta; o carro não precisa de os conhecer
let ecras=Sinc.ler('ecras',null),recentes=Sinc.ler('recentes',[]);const ZONAS=[['a','Aspeto'],['d','Destino'],['c','Carro']];
const doAspeto=['fundo','centro','marca','estilo','cor','letra','botoes','tom','dia','auto'];
const vI=()=>Object.assign(valores(),{ecras}),aI=n=>{if(Array.isArray(n.ecras)){ecras=n.ecras.filter(e=>e&&typeof e.n=='string'&&e.v);Sinc.guardar('ecras',ecras)}aplicar(n)};
// dados de exemplo, só para a pré-visualização
SY={listener:true,notif:3,fix:true,sats:12,bt:true,wifi:3,movel:4,tipo:'4G',media:{title:'Estrada Fora',artist:'Banda Exemplo',p:.36}};play=true;T[0][0]='Estrada Fora';T[0][1]='Banda Exemplo';spd=64;head=312;mov=Date.now()-498*6e4;trip={d:42.6,t:2820,m:2820,max:98};
{const dias=[0,1,2,3].map(i=>new Date(Date.now()+i*864e5).toISOString().slice(0,10));WX={at:Date.now(),current:{temperature_2m:14,weather_code:1},daily:{time:dias,weather_code:[1,0,3,0],temperature_2m_max:[17,18,16,19],temperature_2m_min:[9,10,8,9]}}}
const semApps=()=>!apps.length;
function preparar(){apps=Array.isArray(carro.apps)?carro.apps.filter(a=>Array.isArray(a)&&typeof a[0]=='string'&&typeof a[1]=='string'):[]}
// os atalhos vêm sempre do carro; até lá, lugares vazios
const seguros=()=>slots||Array.from({length:7},()=>['','','','']);
function pintar(){letra();const e=document.documentElement.style;e.setProperty('--a',C[st.c][0]);e.setProperty('--d',C[st.c][1]);document.querySelectorAll('.s').forEach(x=>x.classList.toggle('day',st.day))}
function draw(){
  if(!Sinc.quem())return;const g=slots;slots=seguros();F=N.map((n,i)=>[IK[i],n,i==5?(apps.length||'Todas')+(apps.length?' instaladas':''):cutt(lab(slots[i].find(x=>x)||'')||'Escolher apps',20)]);
  letra();$('defs').innerHTML=defs();
$('ecra').innerHTML=svg('0 0 1920 720',quadro(S[st.s][0]));mute=true;
  corpo();mute=false;slots=g;pintar();mostrarEstado();
}
const svg=(v,b)=>`<svg class="s" viewBox="${v}" aria-hidden="true">${b}</svg>`;
const quadro=k=>{const m=mute;mute=false;const h=home(k,B[st.b][0],M[st.m][0],-1);mute=m;return fundoDe(B[st.b][0],st.day,k)+h.replace(/ role="button" tabindex="0"/g,'')};
const mini1=k=>`<circle cx="960" cy="360" r="209" fill="url(#q)" stroke="url(#r)" stroke-width="5"/>${centre(k)}`;
function corpo(){
  $('zonas').innerHTML=ZONAS.map(([k,n])=>`<button role="tab" data-z="${k}" aria-selected="${k==zona}">${n}</button>`).join('');$('ecra').hidden=$('abas').hidden=zona!='a';
  if(zona=='d')return destinos();if(zona=='c')return doCarro();
  $('abas').innerHTML=TABS.map(([k,n])=>`<button role="tab" data-t="${k}" aria-selected="${k==aba}">${n}</button>`).join('');
  const c=$('corpo');
  if(L[aba]){
    c.innerHTML=(aba=='b'?`<div class="dn" role="group" aria-label="Dia ou noite"><button data-d="0" aria-pressed="${!st.a&&!st.day}">Noite</button><button data-d="1" aria-pressed="${!st.a&&st.day}">Dia</button><button data-d="2" aria-pressed="${st.a}">Automático</button></div>`:'')+`<div id="grelha" class="${aba=='l'||aba=='m'?'tres':''}">`+L[aba].map((x,i)=>{
      const n=aba=='c'?x[2]:aba=='l'||aba=='f'?x[0]:x[1];
      const d=aba=='b'?svg('0 0 1920 1080',x[0]=='foto'&&!foto?ic('photo',960,540,360,'t'):`<svg width="1920" height="1080" viewBox="0 0 1920 720" preserveAspectRatio="xMidYMid slice">${back(x[0],st.day)}</svg>`)
        :aba=='m'?svg('735 135 450 450',mini1(x[0])):aba=='l'?svg('800 220 320 280',badge(i,190))
        :aba=='s'?svg('0 0 1920 720',quadro(x[0]))
        :aba=='f'?`<svg viewBox="0 0 160 80" style="font-family:${x[1]}" fill="#fff" text-anchor="middle" aria-hidden="true"><text x="80" y="42" font-size="${36*x[2]}" font-weight="600">12:48</text><text x="80" y="64" font-size="${14*x[2]}" font-weight="500">Navegação</text></svg>`
        :`<svg viewBox="0 0 160 70" aria-hidden="true"><defs><linearGradient id="k_${i}"><stop stop-color="${x[0]}"/><stop offset="1" stop-color="${x[1]}"/></linearGradient></defs><rect width="160" height="70" fill="url(#k_${i})"/></svg>`;
      return`<button class="o" data-o="${i}" aria-pressed="${st[aba]==i}"><i>${d}</i>${n}</button>`}).join('')+'</div>'
      +(aba=='b'&&foto?'<button class="b s" id="outra" style="margin-top:18px">Escolher outra foto</button>':aba=='c'?(st.c==9?`<h2 style="margin:26px 0 10px">O teu tom</h2><div class="tons" role="group" aria-label="O teu tom">${TONS.map((t,i)=>`<button data-h="${i}" aria-label="Tom ${i+1}" aria-pressed="${st.h==i}" style="background:${t[0]}"></button>`).join('')}</div>`:'')+`<h2 style="margin:26px 0 10px">Botões das apps</h2><div class="dn" role="group" aria-label="Botões das apps">${IC.map((x,i)=>`<button data-i="${i}" aria-pressed="${st.i==i}">${x[0]}</button>`).join('')}</div>`:aba=='l'&&logo?'<button class="b s" id="outra" style="margin-top:18px">Escolher outro logo</button>':'');
  }else if(aba=='g'){const g=ecras||[];
    c.innerHTML='<p>Guarda o ecrã como está agora e volta a ele quando quiseres.</p><button class="b" id="gecra">Guardar este ecrã</button>'+`<div id="grelha">${g.map((e,i)=>`<div><button class="o" style="width:100%" data-p="${i}"><i>${mostra(e.v)}</i>${esc(e.n)}</button><button class="r" style="display:block;margin:auto;padding:0 12px" data-q="${i}" aria-label="Apagar ${esc(e.n)}">Apagar</button></div>`).join('')}</div>`;
  }else if(aba=='a'){
    c.innerHTML=semApps()?'<h2>Falta ligar o carro</h2><p>No rádio, abre o OnHorizon, toca na roda dentada e em Conta e iPhone, e entra com esta conta. Depois aparecem aqui as apps que lá tens.</p><button class="b" id="ver">Procurar outra vez</button>'
      :[...N.slice(0,5),'Favoritos'].map((n,i)=>{const g=i==5?6:i;return`<div class="sec"><h2>${n}</h2>${slots[g].map((k,j)=>{const a=lab(k);return`<button class="linha" data-x="${g}${j}">${a?`<img src="${ICO(k)}" alt="">`:'<span class="v">+</span>'}<span>${esc(a||'Escolher app')}</span></button>`}).join('')}</div>`}).join('');
  }
}
// desenha um ecrã guardado sem mexer no atual
const mostra=v=>{const a=Object.assign({},st);for(const k in NOMES){const[x,l,i]=NOMES[k],j=l.findIndex(q=>q[i]===v[k]);if(j>=0)st[x]=j}st.day=v.auto?sol():!!v.dia;const r=svg('0 0 1920 720',quadro(S[st.s][0]));const cor=st.c==9&&TONS[v.tom]?TONS[v.tom]:C[st.c],dia=st.day;Object.assign(st,a);return r.replace('class="s"',`class="s${dia?' day':''}" style="--a:${cor[0]};--d:${cor[1]}"`)};
function destinos(){const c=$('corpo'),q=$('dq')?$('dq').value:'',e=dest,ha=e&&Date.now()-e.em<432e5;
  c.innerHTML=`<h2>Enviar destino para o carro</h2><p>Escreve uma morada ou o nome de um sítio. No carro aparece um aviso com o botão Ir.</p><input class="campo" id="dq" placeholder="Morada ou sítio" aria-label="Morada ou sítio" maxlength="200" enterkeyhint="send" autocomplete="off"><button class="b" id="denviar">Enviar para o carro</button>`
   +(ha?`<div class="grupo"><div class="op"><span>${esc(e.t)}<small>${(carro.recebido||0)>=e.em?'Já chegou ao carro':semApps()?'Guardado. Falta ligar o carro a esta conta':'Enviado. Chega quando o OnHorizon estiver aberto e com internet'}</small></span></div></div>`:'')
   +(recentes.length?'<h3>Recentes</h3>'+recentes.map((t,i)=>`<button class="linha" data-r="${i}"><span>${esc(t)}</span></button>`).join(''):'');$('dq').value=q}
function enviarDestino(t){t=t.trim().slice(0,200);if(!t){$('dq').focus();return}dest={t,em:Date.now()};put('dest',dest);recentes=[t].concat(recentes.filter(x=>x!=t)).slice(0,6);Sinc.guardar('recentes',recentes);$('dq').value='';$('dq').blur();Sinc.avisar();draw()}
// onde ficou o carro
let lugar=Sinc.ler('lugar',null);const bomLugar=l=>l&&[l.la,l.lo,l.em].every(Number.isFinite)&&Math.abs(l.la)<=90&&Math.abs(l.lo)<=180;
const ha=m=>{m=Math.max(0,Math.round(m/6e4));const h=m/60|0,d=h/24|0;return m<1?'agora mesmo':m<60?'há '+m+' min':d?'há '+d+(d>1?' dias':' dia'):'há '+h+' h'+(m%60?' '+m%60+' min':'')};
function blocoLugar(){if(lug===null)return'';
  if(!lug)return'<div class="sec"><h2>Onde deixei o carro</h2><p>Está desligado. Ligado, o rádio guarda na tua conta o último sítio onde paraste.</p><button class="b" id="lugsim">Ligar</button></div>';
  if(!bomLugar(lugar))return'<div class="sec"><h2>Onde deixei o carro</h2><p>Aparece aqui depois de conduzires e parares com o OnHorizon ligado, com GPS e internet no rádio.</p><button class="b s" id="lugnao">Desligar</button></div>';
  const q=lugar.la+','+lugar.lo,d=new Date(lugar.em),hoje=d.toDateString()==new Date().toDateString();
  return`<div class="sec"><h2>Onde deixei o carro</h2><p>Última paragem ${ha(Date.now()-lugar.em)}, ${hoje?'hoje':d.toLocaleDateString('pt-PT',{weekday:'long',day:'numeric',month:'long'})} às ${d.toLocaleTimeString('pt-PT',{hour:'2-digit',minute:'2-digit'})}.${lugar.pr?` Pode falhar uns ${Math.max(5,+lugar.pr)} metros.`:''}</p><a class="b" href="https://maps.apple.com/?daddr=${q}&dirflg=w">Ir a pé até ao carro</a><a class="b s" href="https://maps.apple.com/?ll=${q}&q=O+meu+carro">Ver no mapa</a><button class="b s" id="lugnao">Desligar e apagar o sítio</button></div>`}
function porLug(v){lug=v;put('lug',v);if(!v){lugar=null;Sinc.guardar('lugar',null);Sinc.gravar('ondash-lugar',{lugar:null}).catch(()=>{})}Sinc.avisar();draw()}
function doCarro(){const c=$('corpo');
  if(semApps()||lim===null){c.innerHTML='<h2>Falta ligar o carro</h2><p>'+(semApps()?'No rádio, abre o OnHorizon, toca na roda dentada e em Conta e iPhone, e entra com esta conta.':'Atualiza o OnHorizon no rádio para a versão 1.6: roda dentada e Atualizar.')+' Depois mudas aqui as definições do carro.</p><button class="b" id="ver">Procurar outra vez</button>';return}
  const e=esc0||[];
  c.innerHTML=blocoLugar()+`<div class="sec"><h2>Aviso de velocidade</h2><p>Apita e acende a margem do ecrã acima deste limite.</p><div class="velos" role="group" aria-label="Limite">${LIMS.map(l=>`<button data-l="${l}" aria-pressed="${lim==l}">${l||'Não'}</button>`).join('')}</div></div>
  <div class="sec"><h2>Ao ligar o carro, abrir</h2><button class="linha" data-x="90">${lab(arr)?`<img src="${ICO(arr)}" alt="">`:'<span class="v">+</span>'}<span>${esc(lab(arr)||'Só o OnHorizon')}</span></button></div>
  <div class="sec"><h2>Apps à vista no carro</h2><p>Toca numa para a esconder ou mostrar. Não a desinstala.</p>${apps.map((a,i)=>`<button class="linha" data-v="${i}" aria-pressed="${!e.includes(a[1])}"${e.includes(a[1])?' style="opacity:.6"':''}><img src="${ICO(a[1])}" alt="" loading="lazy"><span>${esc(a[0])}</span><span style="margin-left:auto;color:var(--claro)">${e.includes(a[1])?'Escondida':'À vista'}</span></button>`).join('')}</div>`}
function mostrarEstado(){const e=Sinc.estado(),r=carro.recebido||0;
  $('estado').textContent=e?Sinc.explicar(e):Sinc.pendente()?'A guardar':semApps()?'Guardado na conta. Falta entrar com ela no carro.':!mudadoEm||r>=mudadoEm?'O carro está atualizado':'Guardado. O carro recebe quando estiver ligado à internet.'}
const say=t=>{$('estado').textContent=t};
function porta(){const q=Sinc.quem();$('login').hidden=!!q;$('dentro').hidden=!q;if(q)draw()}
Sinc.ligar({carro:false,valores:vI,aplicar:aI,porImagem,imagem:k=>k=='foto'?foto:logo,
  depois:async d=>{mudadoEm=d.mudado||0;Sinc.guardar('mudadoEm',mudadoEm);
    const c=await Sinc.buscar('ondash-carro');if(c&&JSON.stringify(c)!==JSON.stringify(carro)){carro=c;Sinc.guardar('carro',c);preparar();draw()}
    if(lug){const p=await Sinc.buscar('ondash-lugar'),l=p&&bomLugar(p.lugar)?p.lugar:null;if(lug&&JSON.stringify(l)!==JSON.stringify(lugar)){lugar=l;Sinc.guardar('lugar',l);if(zona=='c')draw()}}},
  mudou:()=>{if(!Sinc.quem())return;mostrarEstado();if(zona=='a'?aba=='a'&&semApps():document.activeElement!=$('dq'))corpoSo();if($('definicoes').open)pintarDef()}});
const corpoSo=()=>{const g=slots;slots=seguros();corpo();slots=g};
let alvo2='foto';const pedirFoto=a=>{alvo2=a;$('ph').click()};
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
  if(d.z){zona=d.z;draw();$('zonas').querySelector(`[data-z="${zona}"]`).focus({preventScroll:true});scrollTo(0,0)}
  else if(d.l){lim=+d.l;put('lim',lim);Sinc.avisar();draw()}
  else if(d.v){const k=apps[+d.v][1],e=esc0||[];esc0=e.includes(k)?e.filter(x=>x!=k):e.concat(k);put('esc',esc0);Sinc.avisar();draw();$('corpo').querySelector(`[data-v="${d.v}"]`).focus({preventScroll:true})}
  else if(d.r)enviarDestino(recentes[+d.r]);
  else if(b.id=='denviar')enviarDestino($('dq').value);
  else if(b.id=='gecra'){const n=prompt('Nome para este ecrã',S[st.s][1]+', '+B[st.b][1]);if(!n||!n.trim())return;const v=valores(),o={};doAspeto.forEach(k=>{if(v[k]!==undefined)o[k]=v[k]});ecras=(ecras||[]).concat({n:n.trim().slice(0,40),v:o}).slice(-12);Sinc.guardar('ecras',ecras);Sinc.avisar();draw()}
  else if(d.p){aplicar(ecras[+d.p].v);say('Ecrã aplicado')}
  else if(d.q){const e=ecras[+d.q];if(confirm('Apagar "'+e.n+'"?')){ecras=ecras.filter(x=>x!=e);Sinc.guardar('ecras',ecras);Sinc.avisar();draw()}}
  else if(d.t){aba=d.t;draw();$('abas').querySelector(`[data-t="${aba}"]`).scrollIntoView({block:'nearest',inline:'center'});$('abas').querySelector(`[data-t="${aba}"]`).focus({preventScroll:true});scrollTo(0,0)}
  else if(d.d){if(d.d=='2')setAuto();else setDia(d.d=='1');save();draw()}
  else if(d.o){const i=+d.o;if(aba=='b'&&i==7&&!foto)return pedirFoto('foto');if(aba=='l'&&i==23&&!logo)return pedirFoto('logo');st[aba]=i;if(aba=='l')st.m=8;save();draw();const n=document.querySelector(`[data-o="${i}"]`);n&&n.focus({preventScroll:true})}
  else if(d.h){tomar(+d.h);save();draw()}
  else if(d.i){st.i=+d.i;save();draw()}
  else if(d.x)escolher(+d.x[0],+d.x[1]);
  else if(d.e!==undefined&&pick[0]==9){arr=d.e?apps[+d.e-1][1]:'';put('arr',arr);$('esc').close();Sinc.avisar();draw()}
  else if(d.e!==undefined){slots[pick[0]][pick[1]]=d.e?apps[+d.e-1][1]:'';put('slots',slots);$('esc').close();Sinc.avisar();draw()}
  else if(b.id=='lugsim')porLug(true);else if(b.id=='lugnao'){if(!bomLugar(lugar)||confirm('Apagar o sítio do carro e deixar de o guardar?'))porLug(false)}
  else if(b.id=='outra')pedirFoto(aba=='b'?'foto':'logo');
  else if(b.id=='ver'){say('A atualizar');Sinc.correr()}
  else if(b.id=='sair'){Sinc.sair();carro={};apps=[];slots=null;mudadoEm=0;Sinc.guardar('carro',null);Sinc.guardar('mudadoEm',null);['slots','lim','lug','lugar','arr','esc','dest','ecras','recentes'].forEach(k=>Sinc.guardar(k,null));lim=lug=arr=esc0=dest=ecras=lugar=null;recentes=[];zona='a';aba='b';$('definicoes').close();porta()}
  else if(b.id=='definir'){pintarDef();$('versao').textContent='Versão '+nr(VERSAO);$('definicoes').showModal();$('definicoes').scrollTop=0}
  else if(b.id=='voltar')$('definicoes').close();
  else if(b.dataset.n){if(b.dataset.n=='2')setAuto();else setDia(b.dataset.n=='1');save();draw();pintarDef()}
  else if(b.id=='fechar')$('esc').close()});
function escolher(g,i){pick=[g,i];$('esc').firstElementChild.innerHTML=`<header><h2>${g==9?'Ao ligar o carro':g==6?'Favoritos':N[g]}</h2><button class="r" id="fechar">Fechar</button></header><button class="linha" data-e=""><span class="v"></span><span>${g==9?'Só o OnHorizon':'Deixar vazio'}</span></button>`+apps.map((a,j)=>`<button class="linha" data-e="${j+1}"><img src="${ICO(a[1])}" alt="" loading="lazy"><span>${esc(a[0])}</span></button>`).join('');$('esc').showModal();$('esc').scrollTop=0}
$('esc').addEventListener('click',e=>{if(e.target==$('esc'))$('esc').close()});
$('ph').onchange=e=>{const f=e.target.files[0];e.target.value='';if(!f)return;const u=URL.createObjectURL(f),im=new Image(),a=alvo2;
  im.onload=()=>{URL.revokeObjectURL(u);if(porImagem(a,Date.now(),reduzir(im,a=='foto'?1920:512,a=='foto'))){if(a=='foto')st.b=7;else{st.l=23;st.m=8}save();draw()}else say('Não há espaço para guardar a imagem')};
  im.onerror=()=>{URL.revokeObjectURL(u);say('Não consegui abrir a imagem')};im.src=u};
async function fazer(f){const l=[$('ok'),$('nova'),$('esqueci')];l.forEach(x=>x.disabled=true);$('aviso').textContent='Um momento';try{$('aviso').textContent=await f()||''}catch(x){$('aviso').textContent=Sinc.explicar(x.message)}l.forEach(x=>x.disabled=false)}
const entra=nova=>fazer(async()=>{await Sinc.entrar($('nome').value,$('senha').value,nova);$('senha').value='';porta();Sinc.correr()});
$('corpo').addEventListener('keydown',e=>{if(e.target.id=='dq'&&e.key=='Enter'){e.preventDefault();enviarDestino(e.target.value)}});
$('login').onsubmit=e=>{e.preventDefault();entra(false)};$('nova').onclick=()=>{if($('login').reportValidity())entra(true)};
$('esqueci').onclick=()=>fazer(async()=>{const m=$('nome').value;if(!m.includes('@'))return'Só dá para recuperar contas com e-mail. Escreve o e-mail em cima.';await Sinc.recuperar(m);return'Enviámos um e-mail para escolheres outra palavra-passe.'});
preparar();porta();if(Sinc.quem())Sinc.correr();
setInterval(()=>{if(!document.hidden)Sinc.correr()},30000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)Sinc.correr()});

/* ---------- definições e atualizar, como no Norteo e na OnAir ---------- */
const VERSAO='ondash-v'+document.body.dataset.v,nr=v=>v.replace('ondash-v','');
function pintarDef(){
  $('dconta').textContent=Sinc.quem()||'';const h=Sinc.ler('quando',0);
  $('dsinc').textContent=Sinc.estado()?Sinc.explicar(Sinc.estado()):h?'Atualizado às '+new Date(h).toLocaleTimeString('pt-PT',{hour:'2-digit',minute:'2-digit'}):'';
  $('dcarro').textContent=semApps()?'Ainda não ligado. No rádio, toca na roda dentada e em Conta e iPhone.':(carro.versao?'OnHorizon '+carro.versao+', ':'')+apps.length+' apps';
  document.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n=='2'?st.a:!st.a&&(b.dataset.n=='1')==st.day));
}
async function publicada(){const r=await fetch('sw.js?'+Date.now(),{cache:'no-store'});if(!r.ok)throw Error(r.status);const v=/VERSAO="(ondash-v[\d.]+)"/.exec(await r.text());if(!v)throw Error('versao');return v[1]}
/* Instala os ficheiros novos todos e só depois recarrega, para não misturar versões. */
async function atualizar(){
  const r='serviceWorker'in navigator&&await navigator.serviceWorker.getRegistration();
  if(r){await r.update();const n=r.installing||r.waiting;
    if(n&&n.state!='activated')await new Promise((ok,mal)=>{const t=setTimeout(()=>mal(Error('tempo')),45000),ve=()=>{if(n.state=='activated'){clearTimeout(t);ok()}else if(n.state=='redundant'){clearTimeout(t);mal(Error('falhou'))}};n.addEventListener('statechange',ve);ve()})}
  location.reload()}
async function porAtualizar(b,dizer){b.disabled=true;dizer('A atualizar');try{await atualizar()}catch(e){dizer('Não consegui atualizar. Vê se tens rede e tenta outra vez.');b.disabled=false}}
$('datualizar').onclick=async()=>{const b=$('datualizar'),dizer=t=>{$('versao').textContent=t};b.disabled=true;dizer('A procurar');
  try{if(await publicada()==VERSAO){dizer(`Versão ${nr(VERSAO)}. Já tens a mais recente.`);b.disabled=false;return}}catch(e){dizer('Não consegui ver se há versão nova. Vê se tens rede.');b.disabled=false;return}
  porAtualizar(b,dizer)};
/* "Agora não" cala o aviso para essa versão; fica o pontinho na roda. */
let vistoEm=0,calada='';
$('novidade').onclick=()=>{$('bdepois').hidden=true;porAtualizar($('novidade'),t=>{$('btexto').textContent=t}).then(()=>{$('bdepois').hidden=false})};
$('bdepois').onclick=async()=>{$('balao').hidden=true;try{calada=await publicada()}catch(e){}};
async function haNova(){if(document.hidden||Date.now()-vistoEm<15e3||$('novidade').disabled)return;vistoEm=Date.now();
  try{const v=await publicada(),ha=v!=VERSAO;$('definir').classList.toggle('nova',ha);$('balao').hidden=!ha||v==calada}catch(e){vistoEm=0}}
setTimeout(haNova,2000);document.addEventListener('visibilitychange',haNova);addEventListener('pageshow',haNova);addEventListener('online',haNova);setInterval(haNova,6e4);
if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
