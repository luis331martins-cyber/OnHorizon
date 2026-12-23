/* A app do iPhone: escolhe, mostra como fica e deixa na conta. O desenho vem de desenho.js, igual ao do carro. */
let carro=Sinc.ler('carro',null)||{},aba='b',mudadoEm=Sinc.ler('mudadoEm',0);
const ICO=c=>{const x=carro.icones&&carro.icones[c];return x&&/^data:image\/png;base64,[A-Za-z0-9+\/=]+$/.test(x)?x:VAZIO},VAZIO='data:image/gif;base64,R0lGODlhAQABAAAAACw=';
const TABS=[['b','Fundo'],['m','Centro'],['l','Marca'],['s','Estilo'],['c','Cor'],['a','Atalhos'],['q','Conta']],L={b:B,m:M,l:LG,s:S,c:C};
// dados de exemplo, só para a pré-visualização
SY={listener:true,notif:3,fix:true,sats:12,bt:true,net:'4G',media:{title:'Estrada Fora',artist:'Banda Exemplo',p:.36}};play=true;T[0][0]='Estrada Fora';T[0][1]='Banda Exemplo';spd=64;head=312;mov=Date.now()-498*6e4;trip={d:42.6,t:2820,m:2820,max:98};
{const dias=[0,1,2,3].map(i=>new Date(Date.now()+i*864e5).toISOString().slice(0,10));WX={at:Date.now(),current:{temperature_2m:14,weather_code:1},daily:{time:dias,weather_code:[1,0,3,0],temperature_2m_max:[17,18,16,19],temperature_2m_min:[9,10,8,9]}}}
const semApps=()=>!apps.length;
function preparar(){apps=Array.isArray(carro.apps)?carro.apps.filter(a=>Array.isArray(a)&&typeof a[0]=='string'&&typeof a[1]=='string'):[]}
// os atalhos vêm sempre do carro; até lá, lugares vazios
const seguros=()=>slots||Array.from({length:7},()=>['','','','']);
function pintar(){const e=document.documentElement.style;e.setProperty('--a',C[st.c][0]);e.setProperty('--d',C[st.c][1]);document.querySelectorAll('.s').forEach(x=>x.classList.toggle('day',st.day))}
function draw(){
  if(!Sinc.quem())return;const g=slots;slots=seguros();F=N.map((n,i)=>[IK[i],n,i==5?(apps.length||'Todas')+(apps.length?' instaladas':''):cutt(lab(slots[i].find(x=>x)||'')||'Escolher apps',20)]);
  $('defs').innerHTML=defs();
$('ecra').innerHTML=svg('0 0 1920 720',quadro(S[st.s][0]));mute=true;
  corpo();mute=false;slots=g;pintar();mostrarEstado();
}
const svg=(v,b)=>`<svg class="s" viewBox="${v}" aria-hidden="true">${b}</svg>`;
const quadro=k=>{const m=mute;mute=false;const h=home(k,B[st.b][0],M[st.m][0],-1);mute=m;return back(B[st.b][0],st.day)+h.replace(/ role="button" tabindex="0"/g,'')};
const mini1=k=>`<circle cx="960" cy="360" r="209" fill="url(#q)" stroke="url(#r)" stroke-width="5"/>${centre(k)}`;
function corpo(){
  $('abas').innerHTML=TABS.map(([k,n])=>`<button role="tab" data-t="${k}" aria-selected="${k==aba}">${n}</button>`).join('');
  const c=$('corpo');
  if(L[aba]){
    c.innerHTML=(aba=='b'?`<div class="dn" role="group" aria-label="Dia ou noite"><button data-d="0" aria-pressed="${!st.day}">Noite</button><button data-d="1" aria-pressed="${st.day}">Dia</button></div>`:'')+`<div id="grelha" class="${aba=='l'||aba=='m'?'tres':''}">`+L[aba].map((x,i)=>{
      const n=aba=='c'?x[2]:aba=='l'?x[0]:x[1];
      const d=aba=='b'?svg('0 0 1920 1080',x[0]=='foto'&&!foto?ic('photo',960,540,360,'t'):`<svg width="1920" height="1080" viewBox="0 0 1920 720" preserveAspectRatio="xMidYMid slice">${back(x[0],st.day)}</svg>`)
        :aba=='m'?svg('735 135 450 450',mini1(x[0])):aba=='l'?svg('800 220 320 280',badge(i,190))
        :aba=='s'?svg('0 0 1920 720',quadro(x[0]))
        :`<svg viewBox="0 0 160 70" aria-hidden="true"><defs><linearGradient id="k_${i}"><stop stop-color="${x[0]}"/><stop offset="1" stop-color="${x[1]}"/></linearGradient></defs><rect width="160" height="70" fill="url(#k_${i})"/></svg>`;
      return`<button class="o" data-o="${i}" aria-pressed="${st[aba]==i}"><i>${d}</i>${n}</button>`}).join('')+'</div>'
      +(aba=='b'&&foto?'<button class="b s" id="outra" style="margin-top:18px">Escolher outra foto</button>':aba=='l'&&logo?'<button class="b s" id="outra" style="margin-top:18px">Escolher outro logo</button>':'');
  }else if(aba=='a'){
    c.innerHTML=semApps()?'<h2>Falta ligar o carro</h2><p>No rádio, abre o OnDash, vai a Personalizar, Sistema, Ligar ao iPhone e entra com esta conta. Depois aparecem aqui as apps que lá tens.</p><button class="b" id="ver">Procurar outra vez</button>'
      :[...N.slice(0,5),'Favoritos'].map((n,i)=>{const g=i==5?6:i;return`<div class="sec"><h2>${n}</h2>${slots[g].map((k,j)=>{const a=lab(k);return`<button class="linha" data-x="${g}${j}">${a?`<img src="${ICO(k)}" alt="">`:'<span class="v">+</span>'}<span>${esc(a||'Escolher app')}</span></button>`}).join('')}</div>`}).join('');
  }else c.innerHTML=`<h2>${esc(Sinc.quem())}</h2><p>É a mesma conta do Norteo, do Alô e do OnAir.</p><p>${semApps()?'O carro ainda não entrou nesta conta. No rádio, abre o OnDash e vai a Personalizar, Sistema, Ligar ao iPhone.':'O carro está ligado, com '+apps.length+' apps.'}</p><button class="b" id="ver">Atualizar agora</button><button class="b s" id="sair">Terminar sessão</button>`;
}
function mostrarEstado(){const e=Sinc.estado(),r=carro.recebido||0;
  $('estado').textContent=e?Sinc.explicar(e):Sinc.pendente()?'A guardar':semApps()?'Guardado na conta. Falta entrar com ela no carro.':!mudadoEm||r>=mudadoEm?'O carro está atualizado':'Guardado. O carro recebe quando estiver ligado à internet.'}
const say=t=>{$('estado').textContent=t};
function porta(){const q=Sinc.quem();$('login').hidden=!!q;$('dentro').hidden=!q;if(q)draw()}
Sinc.ligar({carro:false,valores,aplicar,porImagem,imagem:k=>k=='foto'?foto:logo,
  depois:async d=>{mudadoEm=d.mudado||0;Sinc.guardar('mudadoEm',mudadoEm);
    const c=await Sinc.buscar('ondash-carro');if(c&&JSON.stringify(c)!==JSON.stringify(carro)){carro=c;Sinc.guardar('carro',c);preparar();draw()}},
  mudou:()=>{if(!Sinc.quem())return;mostrarEstado();if(aba=='q'||aba=='a'&&semApps())corpoSo()}});
const corpoSo=()=>{const g=slots;slots=seguros();corpo();slots=g};
let alvo2='foto';const pedirFoto=a=>{alvo2=a;$('ph').click()};
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
  if(d.t){aba=d.t;draw();$('abas').querySelector(`[data-t="${aba}"]`).scrollIntoView({block:'nearest',inline:'center'});$('abas').querySelector(`[data-t="${aba}"]`).focus({preventScroll:true});scrollTo(0,0)}
  else if(d.d){st.day=d.d=='1';save();draw()}
  else if(d.o){const i=+d.o;if(aba=='b'&&i==7&&!foto)return pedirFoto('foto');if(aba=='l'&&i==23&&!logo)return pedirFoto('logo');st[aba]=i;if(aba=='l')st.m=8;save();draw();const n=document.querySelector(`[data-o="${i}"]`);n&&n.focus({preventScroll:true})}
  else if(d.x)escolher(+d.x[0],+d.x[1]);
  else if(d.e!==undefined){slots[pick[0]][pick[1]]=d.e?apps[+d.e-1][1]:'';put('slots',slots);$('esc').close();Sinc.avisar();draw()}
  else if(b.id=='outra')pedirFoto(aba=='b'?'foto':'logo');
  else if(b.id=='ver'){say('A atualizar');Sinc.correr()}
  else if(b.id=='sair'){Sinc.sair();carro={};apps=[];slots=null;mudadoEm=0;Sinc.guardar('carro',null);Sinc.guardar('mudadoEm',null);Sinc.guardar('slots',null);aba='b';porta()}
  else if(b.id=='fechar')$('esc').close()});
function escolher(g,i){pick=[g,i];$('esc').firstElementChild.innerHTML=`<header><h2>${g==6?'Favoritos':N[g]}</h2><button class="r" id="fechar">Fechar</button></header><button class="linha" data-e=""><span class="v"></span><span>Deixar vazio</span></button>`+apps.map((a,j)=>`<button class="linha" data-e="${j+1}"><img src="${ICO(a[1])}" alt="" loading="lazy"><span>${esc(a[0])}</span></button>`).join('');$('esc').showModal();$('esc').scrollTop=0}
$('esc').addEventListener('click',e=>{if(e.target==$('esc'))$('esc').close()});
$('ph').onchange=e=>{const f=e.target.files[0];e.target.value='';if(!f)return;const u=URL.createObjectURL(f),im=new Image(),a=alvo2;
  im.onload=()=>{URL.revokeObjectURL(u);if(porImagem(a,Date.now(),reduzir(im,a=='foto'?1920:512,a=='foto'))){if(a=='foto')st.b=7;else{st.l=23;st.m=8}save();draw()}else say('Não há espaço para guardar a imagem')};
  im.onerror=()=>{URL.revokeObjectURL(u);say('Não consegui abrir a imagem')};im.src=u};
async function fazer(f){const l=[$('ok'),$('nova'),$('esqueci')];l.forEach(x=>x.disabled=true);$('aviso').textContent='Um momento';try{$('aviso').textContent=await f()||''}catch(x){$('aviso').textContent=Sinc.explicar(x.message)}l.forEach(x=>x.disabled=false)}
const entra=nova=>fazer(async()=>{await Sinc.entrar($('nome').value,$('senha').value,nova);$('senha').value='';porta();Sinc.correr()});
$('login').onsubmit=e=>{e.preventDefault();entra(false)};$('nova').onclick=()=>{if($('login').reportValidity())entra(true)};
$('esqueci').onclick=()=>fazer(async()=>{const m=$('nome').value;if(!m.includes('@'))return'Só dá para recuperar contas com e-mail. Escreve o e-mail em cima.';await Sinc.recuperar(m);return'Enviámos um e-mail para escolheres outra palavra-passe.'});
preparar();porta();if(Sinc.quem())Sinc.correr();
setInterval(()=>{if(!document.hidden)Sinc.correr()},30000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)Sinc.correr()});
if('serviceWorker'in navigator&&location.protocol=='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});
