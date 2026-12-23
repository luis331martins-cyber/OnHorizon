/* Conta do Norteo e sincronização. O mesmo ficheiro serve o carro e o iPhone.
   Cada definição é um campo de households/RUMO…/files/ondash, por isso mudar uma não apaga as outras.
   A chave não é secreta: quem protege os dados são as regras do Firestore. Sem encadeamento opcional: os rádios têm WebViews antigos. */
const Sinc=(()=>{
const CHAVE='AIzaSyDWHdg-oDKxajewRlQa1IYJrvVOhrxJeqs',SUFIXO='@rumo-gps.invalid',RAIZ='projects/casa-martins-a983d/databases/(default)/documents';
const B=window.BASES||{auth:'https://identitytoolkit.googleapis.com',token:'https://securetoken.googleapis.com',dados:'https://firestore.googleapis.com'};
const ler=(k,d)=>{try{const v=JSON.parse(localStorage.getItem('ondash:'+k));return v===null?d:v}catch(e){return d}};
const guardar=(k,v)=>{try{v===null?localStorage.removeItem('ondash:'+k):localStorage.setItem('ondash:'+k,JSON.stringify(v));return true}catch(e){return false}};
let s=ler('conta',null),bilhete='',ate=0,aRenovar=null,ap=null,aCorrer=false,outra=false,tempo=0,estado='';
// base: o último valor que se sabe estar na conta. O que for diferente ainda está por enviar.
let base=ler('base',{});
const erro=(c,e)=>Object.assign(new Error(c),{estado:e||0});
async function pedir(u,o){
  const a=new AbortController(),t=setTimeout(()=>a.abort(),25000);let r,j;
  try{r=await fetch(u,Object.assign({signal:a.signal},o));j=await r.json().catch(()=>({}))}catch(e){throw erro('REDE')}finally{clearTimeout(t)}
  if(!r.ok)throw erro(String(j.error&&j.error.message||r.status).split(' ')[0],r.status);
  return j;
}
const json=(m,c)=>({method:m,headers:{'Content-Type':'application/json'},body:JSON.stringify(c)});
const comoEmail=q=>{q=q.trim();return q.includes('@')?q:q.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/\s+/g,'.')+SUFIXO};
const letras=n=>Array.from(crypto.getRandomValues(new Uint8Array(n)),x=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[x%32]).join('');
function autorizar(){
  if(Date.now()<ate)return Promise.resolve(bilhete);
  if(!aRenovar)aRenovar=(async()=>{const eu=s;
    try{const j=await pedir(`${B.token}/v1/token?key=${CHAVE}`,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(eu.renovar)});
      if(s!==eu)throw erro('SAIU');
      bilhete=j.id_token;ate=Date.now()+(j.expires_in-300)*1000;s.renovar=j.refresh_token;guardar('conta',s);return bilhete}
    finally{aRenovar=null}})();
  return aRenovar;
}
const doc=async(c,o)=>{const b=await autorizar();o=o||{};o.headers=Object.assign({Authorization:'Bearer '+b},o.headers);return pedir(`${B.dados}/v1/${RAIZ}/${c}`,o)};
const por=(c,f)=>doc(c,json('PATCH',{fields:f}));
const t=x=>({stringValue:x}),agora=()=>({timestampValue:new Date().toISOString()});
const campos=d=>{const r={},f=d.fields||{};for(const k in f)if(f[k].stringValue!==undefined&&k!='id'&&k!='file')try{r[k]=JSON.parse(f[k].stringValue)}catch(e){}return r};
async function buscar(n){try{return campos(await doc(`households/${s.codigo}/files/${n}`))}catch(e){if(e.estado===404)return null;throw e}}
/* Só mexe nos campos indicados e devolve o documento inteiro. */
async function gravar(n,v){
  const f={id:t(n),file:t(n)};for(const k in v)f[k]=t(JSON.stringify(v[k]));
  return campos(await doc(`households/${s.codigo}/files/${n}?${Object.keys(f).map(k=>'updateMask.fieldPaths='+k).join('&')}`,json('PATCH',{fields:f})));
}
async function entrar(nome,senha,nova){
  const j=await pedir(`${B.auth}/v1/accounts:${nova?'signUp':'signInWithPassword'}?key=${CHAVE}`,json('POST',{email:comoEmail(nome),password:senha,returnSecureToken:true}));
  s={uid:j.localId,nome:comoEmail(nome).replace(SUFIXO,''),renovar:j.refreshToken};bilhete=j.idToken;ate=Date.now()+(j.expiresIn-300)*1000;
  try{
    let c='';
    try{const d=await doc('users/'+s.uid);c=d.fields&&d.fields.code?d.fields.code.stringValue:''}catch(e){if(e.estado!==404)throw e}
    if(c&&!c.startsWith('RUMO'))throw erro('CASA');
    if(!c){c='RUMO'+letras(28);
      await por('households/'+c,{created:agora(),by:t(s.uid)});
      await por(`households/${c}/members/${s.uid}`,{joined:agora()});
      await por('users/'+s.uid,{code:t(c),updated:agora()})}
    s.codigo=c;base={};guardar('base',base);guardar('novo',true);guardar('conta',s);
  }catch(e){sair();throw e}
}
function sair(){s=null;bilhete='';ate=0;base={};estado='';clearTimeout(tempo);for(const k of ['conta','base','novo','quando','recebido','apps'])guardar(k,null)}
const recuperar=m=>pedir(`${B.auth}/v1/accounts:sendOobCode?key=${CHAVE}`,json('POST',{requestType:'PASSWORD_RESET',email:m.trim()}));
const igual=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const porEnviar=()=>{const v=ap.valores(),r={};for(const k in v)if(v[k]!==null&&!igual(v[k],base[k]))r[k]=v[k];return r};
const IMAGENS=['foto','logo'];
/* ap: {carro, valores():{campo:valor ou null se ainda não há}, aplicar({campo:valor}), imagem(nome), porImagem(nome,versão,dados), depois(doc), mudou(estado)} */
async function correr(){
  if(!s||!ap)return;
  if(aCorrer){outra=true;return}
  aCorrer=true;clearTimeout(tempo);const eu=s,mesmo=()=>{if(s!==eu)throw erro('SAIU')};
  try{
    let d=null;
    if(ler('novo',false)){
      // primeira vez nesta conta: manda o que já lá está; o carro acrescenta o que faltar
      d=await buscar('ondash')||{};mesmo();const v=ap.valores();
      for(const k in v)if(d[k]===undefined){if(!ap.carro)base[k]=v[k]}else base[k]=v[k];
      guardar('base',base);guardar('novo',null);
    }
    const env=porEnviar();
    if(Object.keys(env).length){
      for(const n of IMAGENS)if(env[n]){const x=ap.imagem(n);if(x){await gravar('ondash-'+n,{v:env[n],dados:x});mesmo()}else delete env[n]}
      if(!ap.carro)env.mudado=Date.now();
      d=await gravar('ondash',env);mesmo();
      for(const k in env)if(k!='mudado')base[k]=env[k];
      guardar('base',base);
    }else if(!d){d=await buscar('ondash')||{};mesmo()}
    const pend=porEnviar(),v=ap.valores(),novo={};
    for(const k in v){
      if(pend[k]!==undefined||d[k]===undefined||igual(d[k],v[k]))continue;
      if(IMAGENS.includes(k)){if(d[k]){const x=await buscar('ondash-'+k);mesmo();if(!x||!x.dados||x.v!==d[k])continue;if(!ap.porImagem(k,d[k],x.dados))continue}}
      else novo[k]=d[k];
      base[k]=d[k];
    }
    if(Object.keys(novo).length)ap.aplicar(novo);
    // o que o aparelho não soube usar fica como estava, sem ser reenviado
    const fim=ap.valores();for(const k in novo)if(!igual(fim[k],novo[k]))base[k]=fim[k];
    guardar('base',base);
    if(ap.depois){await ap.depois(d);mesmo()}
    guardar('quando',Date.now());estado='';
  }catch(e){if(e.message!='SAIU')estado=e.message||'ERRO'}
  aCorrer=false;ap.mudou(estado);
  if(outra){outra=false;avisar()}
}
/* Chamar depois de cada mudança: junta as que vêm seguidas. */
function avisar(){if(!s||!ap)return;clearTimeout(tempo);tempo=setTimeout(correr,1200)}
const FORA=['FORA','TOKEN_EXPIRED','INVALID_REFRESH_TOKEN','USER_DISABLED','USER_NOT_FOUND'];
const explicar=c=>['INVALID_LOGIN_CREDENTIALS','EMAIL_NOT_FOUND','INVALID_PASSWORD','INVALID_EMAIL'].includes(c)?'O nome ou a palavra-passe não estão certos.':c=='EMAIL_EXISTS'?'Já existe uma conta com esse nome.':c=='WEAK_PASSWORD'?'A palavra-passe precisa de pelo menos 6 caracteres.':c=='TOO_MANY_ATTEMPTS_TRY_LATER'?'Demasiadas tentativas. Espera um pouco e tenta outra vez.':c=='CASA'?'Essa conta é da app Casa Martins. Usa a do Norteo.':c=='REDE'?'Sem internet. As mudanças seguem quando houver rede.':FORA.includes(c)?'A sessão acabou. Termina a sessão e entra outra vez.':'Não deu ('+c+'). Tenta outra vez.';
return{ligar:x=>{ap=x},quem:()=>s&&s.nome,entrar,sair,recuperar,correr,avisar,buscar,gravar,ler,guardar,explicar,pendente:()=>!!(s&&ap&&Object.keys(porEnviar()).length),estado:()=>estado};
})();
/* Reduz uma imagem até caber num documento da conta (1 MB). */
const reduzir=(im,lado,jpeg)=>{let q=Math.min(1,lado/Math.max(im.width,im.height)),z=.82,d='';for(let i=0;i<9;i++){const c=document.createElement('canvas');c.width=Math.max(1,im.width*q);c.height=Math.max(1,im.height*q);c.getContext('2d').drawImage(im,0,0,c.width,c.height);d=c.toDataURL(jpeg?'image/jpeg':'image/png',z);if(d.length<700000)break;if(jpeg&&z>.6)z-=.1;else q*=.8}return d};
