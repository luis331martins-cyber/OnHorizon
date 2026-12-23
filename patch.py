import re
s=open('base.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# página
cut('<title>','<style>','<title>OnDash</title>\n<meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no">\n')
r("<style>","<style>\n@font-face{font-family:Saira;src:url(saira.woff2) format('woff2');font-weight:100 900}\nhtml,body{height:100%;overflow:hidden;-webkit-tap-highlight-color:transparent}\n#bgs,#s{position:fixed;top:0;left:0;width:100%;height:100%}")
r("min-width:860px;max-height:100vh;margin:auto;user-select:none;touch-action:pan-x pan-y;","overflow:visible;user-select:none;-webkit-user-select:none;touch-action:none;")
cut('<header>','<div id="w">','')
cut('<div id="w">','<script>{','<svg id="bgs" viewBox="0 0 1920 720" preserveAspectRatio="xMidYMid slice"></svg><svg id="s" viewBox="0 0 1920 720"></svg><input id="ph" type="file" accept="image/*" hidden>\n')
r('<script>{','<script>')
r('}</script></body>','</script></body>')
# dados reais
cut("const F=[[","const C=[[","""const esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),cutt=(t,n)=>{t=[...String(t)];return esc(t.length>n?t.slice(0,n-1).join('').trim()+'…':t.join(''))};
const get=(k,d)=>{try{const v=JSON.parse(localStorage.getItem(k));return v===null?d:v}catch(e){return d}},put=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){return false}};
const N=['Rádio','Navegação','Música','Telefone','Internet','Apps'],IK=['radio','nav','music','phone','web','apps'];
let apps=[],slots=get('slots',null),pick=null,page=0,ar=0,SY={},WX=get('wx',null),spd=null,head=-1,gpsAt=0,trip={d:0,t:0,m:0,max:0},mov=0,vmax=30;
const loadApps=()=>{apps=JSON.parse(Rumo.apps())},lab=c=>{const a=apps.find(x=>x[1]==c);return a?a[0]:''};
const G0=[[/^pt\.onair\.radio/,/radio|\\bfm\\b|dab|tunein/i,/dab/i,/tunein/i],[/^pt\.rumo\.app/,/waze/i,/apps\\.maps|google maps/i,/tomtom|sygic|here\\.app|navi/i],[/spotify/i,/youtube\\.music|ytmusic/i,/music|m[úu]sica|player/i,/usb|file|ficheiro/i],[/^pt\.contactos\.carro/,/dialer|phone|telefone|\\bbt\\b|bluetooth/i,/contact/i,/whatsapp/i],[/chrome|browser|internet/i,/youtube(?!\\.music)/i,/\\.gm\\b|gmail|mail/i,/news|not[íi]cias/i]];
const auto=()=>{slots=G0.map((l,g)=>{const u=[];l.forEach(q=>{const a=apps.find(x=>!u.includes(x[1])&&(q.test(x[0])||q.test(x[1])));u.push(a?a[1]:'')});return u});slots[6]=[slots[1][0],slots[2][0],slots[3][0],slots[0][0]];put('slots',slots)};
const rowsF=()=>N.map((n,i)=>[IK[i],n,i==5?apps.length+' instaladas':cutt(lab(slots[i].find(x=>x)||'')||'Escolher apps',20)]);
let F=[],T=[['Nada a tocar','','#f2a65a','#7a2048']];const tr=0;
const wx=c=>c==0?['sun','Céu limpo']:c<3?['cloud','Pouco nublado']:c==3?['cloud','Nublado']:c<50?['cloud','Nevoeiro']:c<70||c>=80&&c<83?['rain','Chuva']:c<80||c<90?['rain','Neve']:['rain','Trovoada'];
const wd=i=>new Date(WX.daily.time[i]+'T12:00').toLocaleDateString('pt-PT',{weekday:'short'}).slice(0,3).replace(/^./,c=>c.toUpperCase());
const wok=()=>WX&&Date.now()-WX.at<3*36e5,deg=v=>Math.round(v)+'°';
const park=()=>{if(!mov)return'Sem dados';const m=(Date.now()-mov)/6e4|0;return m<1?'Em viagem':(m>=60?(m/60|0)+' h ':'')+m%60+' min'};
const cover=(x,y,z,id)=>SY.media&&SY.media.art?`<image href="art?${ar}" x="${x}" y="${y}" width="${z}" height="${z}" preserveAspectRatio="xMidYMid slice" clip-path="url(#${id})"/>`:'';
const prog=()=>SY.media?SY.media.p:0;
""")
r("bell:'M6 17V","rain:'M7 15a4.200 4.200 0 0 1 0-8.500 6 6 0 0 1 11.500 1.500A3.600 3.600 0 0 1 18 15zM8 18l-1 3M12.500 18l-1 3M17 18l-1 3',bell:'M6 17V")
r("play=true,open=-1,panel='',foto='',mute=false,toast='';","open=-1,panel='',foto=get('foto',''),mute=false,toast='';")
r("let logo=''","let logo=get('logo','')"); r("tr=0,open","play=false,open")
r("['b',7],['m',9],['l',23]","['b',8],['m',9],['l',24]")
r("cache[k+d]??=(()=>{","cache[k+d]||(cache[k+d]=(()=>{"); r("return h})()}\nconst back","return h})())}\nconst back")
# atalhos
cut("const short=(L,p)=>","const badge=","""const short=(g)=>slots[g].map((c,i)=>{const x=X+(i%2?74:-74),y=i<2?262:392,n=lab(c);return btn('x'+i,esc(n||'Escolher app'),n?`<rect class="f" x="${x-60}" y="${y-48}" width="120" height="126" rx="20" fill="transparent"/><image href="icon/${encodeURI(c)}" x="${x-42}" y="${y-42}" width="84" height="84"/>${tx(cutt(n,11),x,y+72,23,mm)}`:`<rect class="f" x="${x-42}" y="${y-42}" width="84" height="84" rx="22" fill="var(--l)"/><path class="i t" style="stroke-width:5" d="M${x-18} ${y}h36M${x} ${y-18}v36"/>${tx('Escolher',x,y+72,23,mm)}`)}).join('');
""")
r("return short(['Waze','Spotify','Marcar','Radares'],'x')}","return short(6)}")
r("short(F[op][3],'x')","short(op)")
# velocímetro
r("""<path d="${arc(172,140,216)}" fill="none" stroke="var(--a)" stroke-width="16"/>`;for""","""${spd>1?`<path d="${arc(172,140,140+Math.min(spd,220)*260/220)}" fill="none" stroke="var(--a)" stroke-width="16"/>`:''}`;for""")
cut("return h+tx('64'"," if(k=='rel')","return h+tx(spd===null?'--':Math.round(spd),X,396,116,mid,600)+tx('km/h',X,434,26,mm)+(spd===null?tx('À espera do GPS',X,492,23,mm):'')}\n")
r("+tx(play?'A tocar':'Em pausa',X,515,21,mw)","+(SY.media?tx(play?'A tocar':'Em pausa',X,515,21,mw):'')")
r("tx(T[tr][0],X,442,34,mw,700)}${tx(T[tr][1],X,476,25,mw)}","tx(cutt(T[tr][0],18),X,442,34,mw,700)}${tx(cutt(T[tr][1],22),X,476,25,mw)}")
r("""${rc(760,330,400,230,'url(#dk)')}</g>""","""${cover(760,160,400,'cc')}${rc(760,330,400,230,'url(#dk)')}</g>""")
r("""<path d="${arc(200,-90,30+tr*50)}" fill="none" stroke="var(--a)" stroke-width="10" stroke-linecap="round"/>`""","""${prog()>.01?`<path d="${arc(200,-90,-90+Math.min(prog(),.999)*360)}" fill="none" stroke="var(--a)" stroke-width="10" stroke-linecap="round"/>`:''}`""")
r('rotate(48 960 360)','rotate(${-Math.max(head,0)} 960 360)'); r('rotate(-48 ${x} ${y})','rotate(${Math.max(head,0)} ${x} ${y})')
r("tx('312°',X,380,74,mid,600)+tx('Noroeste',X,418,27,mm)","tx(head<0?'--':Math.round(head)%360+'°',X,380,74,mid,600)+tx(head<0?'Em andamento':['Norte','Nordeste','Este','Sudeste','Sul','Sudoeste','Oeste','Noroeste'][Math.round(head/45)%8],X,418,head<0?22:27,mm)")
cut(" if(k=='tem')return"," if(k=='via')",""" if(k=='tem'){if(!wok())return ic('cloud',X,300,110,'t')+tx('Sem meteorologia',X,405,30,mid,600)+tx('Precisa de GPS e internet',X,445,23,mm);const w=wx(WX.current.weather_code);return ic(w[0],890,268,96,'c')+tx(deg(WX.current.temperature_2m),1030,300,84,mid,600)+tx(w[1],X,374,30,mid)+[1,2,3].map((i,j)=>tx(wd(i),870+j*90,425,22,mm)+ic(wx(WX.daily.weather_code[i])[0],870+j*90,452,34,'c')+tx(deg(WX.daily.temperature_2m_max[i]),870+j*90,498,25,mid,600)).join('')}
""")
r("tx('42,6 km',X","tx(trip.d.toFixed(1).replace('.',',')+' km',X")
r("[['Tempo','0:47',-85],['Média','54 km/h',85]]","[['Tempo',(trip.t/3600|0)+':'+String((trip.t/60|0)%60).padStart(2,'0'),-85],['Média',(trip.m>60?Math.round(trip.d/trip.m*3600):0)+' km/h',85]]")
r("'Máxima 98 km/h'","'Máxima '+Math.round(trip.max)+' km/h'")
# estilo iPhone
r("let h=b+(mute?'':","let h=(mute?b:'')+(mute?'':")
r("+tx('8° em Lisboa',1500,80,30,'text-anchor=\"end\" class=\"sh\"')+ic('bell',1560,70,38,'t')+tx('3',1586,80,30,'class=\"sh\"')+ic('sat',1652,70,38,'t')+ic('bt',1716,70,38,'t')+tx('4G',1756,80,30,'class=\"sh\"',600)+ic('sig',1836,66,42,'t')","+(SY.listener?ic('bell',1380,70,38,'t')+tx(SY.notif,1406,80,30,'class=\"sh\"'):'')+ic('sat',1484,70,38,'t')+tx(SY.fix?SY.sats:'Sem GPS',1512,80,30,'class=\"sh\"')+(SY.bt?ic('bt',1674,70,38,'t'):'')+tx(SY.net||'Sem rede',1808,80,30,'text-anchor=\"end\" class=\"sh\"',600)+ic('sig',1844,66,42,'t')")
r("fill=\"${T[tr][3]}\"/></svg>`+tx(T[tr][0],280,190,36,'',600)+tx(T[tr][1],280,226,27,'class=\"m\"')","fill=\"${T[tr][3]}\"/>${cover(760,160,400,'ca')}</svg>`+tx(cutt(T[tr][0],17),280,190,36,'',600)+tx(cutt(T[tr][1],26),280,226,27,'class=\"m\"')")
r("130+tr*60,7","360*prog(),7")
cut(" h+=tx('8°',1276,226"," F.forEach((x,i)=>{const X0",""" if(wok()){const w=wx(WX.current.weather_code);h+=tx(deg(WX.current.temperature_2m),1276,226,92,'',300)+tx(w[1],1276,280,29)+tx('Máx. '+deg(WX.daily.temperature_2m_max[0])+', mín. '+deg(WX.daily.temperature_2m_min[0]),1276,318,26,'class="m"')+[1,2,3].map((i,j)=>tx(wd(i),1600+j*105,182,26,mm)+ic(wx(WX.daily.weather_code[i])[0],1600+j*105,234,52,'t')+tx(deg(WX.daily.temperature_2m_max[i]),1600+j*105,310,30,mid,600)).join('')}
 else h+=ic('cloud',1340,238,100,'t')+tx('Sem meteorologia',1430,232,36,'',600)+tx('Precisa de GPS e internet',1430,274,27,'class="m"');
""")
r("tx('8 h 18 min',264,663,30)","tx(park(),264,663,30)")
r("+ic('mic',86,652,38,'t')+tx('Voz',114,663,30)","+btn('voice','Voz',R(44,616,150,72,36,'class=\"f\" fill=\"transparent\"')+ic('mic',86,652,38,'t')+tx('Voz',114,663,30))",0 if "h+=ic('mic',86" in s else 1) if "+ic('mic',86" in s else r("h+=ic('mic',86,652,38,'t')+tx('Voz',114,663,30)","h+=btn('voice','Voz',R(44,616,150,72,36,'class=\"f\" fill=\"transparent\"')+ic('mic',86,652,38,'t')+tx('Voz',114,663,30))")
# outros estilos
r("let h=back(bk,st.day)+`<circle","let h=(mute?back(bk,st.day):'')+`<circle")
r("sub=i==2?T[tr][0]:x[2]","sub=i==2&&SY.media?cutt(T[tr][0],20):x[2]")
r("tx('4G',112,85,30)","tx(SY.net||'Sem rede',112,85,30)"); r("ic('sat',200,74,38,'t')+tx('25 satélites',228,85,30)+ic('bt',454,74,38,'t')","ic('sat',270,74,38,'t')+tx(SY.fix?SY.sats:'Sem GPS',298,85,30)+(SY.bt?ic('bt',454,74,38,'t'):'')")
r("tx('3',1548,85,30)","tx(SY.listener?SY.notif:'--',1548,85,30)"); r("tx('8° em Lisboa',1654,85,30)","tx(wok()?deg(WX.current.temperature_2m):'--',1654,85,30)")
r("ic('mic',84,646,38,'t')+tx('Voz',112,657,30)","btn('voice','Voz','<rect class=\"f\" x=\"44\" y=\"612\" width=\"160\" height=\"68\" rx=\"34\" fill=\"transparent\"/>'+ic('mic',84,646,38,'t')+tx('Voz',112,657,30))")
r("tx('8 h 18 min',286,657,30)","tx(park(),286,657,30)")
# painéis
r("['c','Cor']],L={","['c','Cor'],['y','Sistema']],L={"); r("+ar(-137,-43)+ar(43,137)","+arq(-137,-43)+arq(43,137)",0) if False else None
r("let h=back(B[st.b][0],st.day)+rc(0,0,1920,720,","let h=rc(-2000,-1500,6000,4000,")
r(" L.forEach((x,i)=>{const three"," if(panel=='y')return h+system();\n L.forEach((x,i)=>{const three")
r("function draw(){const foc","""const DG=()=>JSON.parse(Rumo.diag());let diagOn=false;
function system(){const x0=44;if(diagOn){return btn('d0','Voltar',`<rect class="f" x="1400" y="30" width="236" height="76" rx="38" fill="url(#g)" stroke="var(--l)"/>${tx('Voltar',1518,79,32,mid,600)}`)+tx('Mexe no volume no volante e no rádio, e tira uma foto a este ecrã',x0,160,32,'',600)+DG().slice(0,16).map((l,i)=>tx(cutt(l,125),x0,212+i*32,25,i<3?'':'class="m"')).join('')}
 return [['home','Ecrã principal','Abrir o OnDash quando o rádio liga e no botão Home',SY.home],['listener','Música e notificações','Mostrar e controlar a música que está a tocar',SY.listener],['overlay','Volume sobre outras apps','Mostrar o volume quando estás no Waze, por exemplo',SY.overlay],['gps','Localização','Velocidade, bússola, viagem e meteorologia',SY.gps]].map(([k,t,d,on],i)=>{const y=132+i*106;return btn('s:'+k,t,`<rect class="f" x="${x0}" y="${y}" width="1832" height="94" rx="24" fill="url(#g)" stroke="var(--l)"/>${tx(t,x0+36,y+42,32,'',600)}${tx(d,x0+36,y+76,25,'class="m"')}<rect x="1620" y="${y+17}" width="226" height="60" rx="30" fill="${on?'var(--l)':'var(--a)'}"/>${tx(on?'Ativo':'Ativar',1733,y+58,28,on?mid:mw,600)}`)}).join('')+[['d1','Diagnóstico'],['s:settings','Definições do rádio'],['trip','Repor viagem']].map(([k,t],i)=>btn(k,t,`<rect class="f" x="${x0+i*620}" y="572" width="592" height="94" rx="24" fill="url(#g)" stroke="var(--l)"/>${tx(t,x0+296+i*620,630,32,mid,600)}`)).join('')}
function drawer(){const P=24,L=pick?[['Deixar vazio','']].concat(apps):apps,n=Math.max(1,Math.ceil(L.length/P));page=Math.max(0,Math.min(n-1,page));
 return rc(-2000,-1500,6000,4000,st.day?'#eceef2':'#0b0c10','opacity=".9"')+tx(pick?'Escolher app para '+(pick[0]==6?'Favoritos':N[pick[0]]):'Apps',60,82,42,'',600)+btn('close','Fechar',`<rect class="f" x="1660" y="30" width="216" height="76" rx="38" fill="var(--t)"/><text x="1768" y="79" font-size="32" font-weight="600" ${mid} style="fill:var(--in)">Fechar</text>`)
 +L.slice(page*P,page*P+P).map((a,i)=>{const x=165+i%8*227,y=190+(i/8|0)*172;return btn('a'+(page*P+i),esc(a[0]),`<rect class="f" x="${x-105}" y="${y-62}" width="210" height="160" rx="24" fill="transparent"/>${a[1]?`<image href="icon/${encodeURI(a[1])}" x="${x-50}" y="${y-54}" width="100" height="100"/>`:`<rect x="${x-50}" y="${y-54}" width="100" height="100" rx="24" fill="var(--l)"/>`}${tx(cutt(a[0],16),x,y+82,25,mid)}`)}).join('')
 +(n>1?btn('pg-','Página anterior',`<rect class="f" x="700" y="638" width="150" height="66" rx="33" fill="url(#g)" stroke="var(--l)"/>${ic('prev',775,671,36,'t')}`)+tx(page+1+' de '+n,X,682,30,mid)+btn('pg+','Página seguinte',`<rect class="f" x="1070" y="638" width="150" height="66" rx="33" fill="url(#g)" stroke="var(--l)"/>${ic('next',1145,671,36,'t')}`):'')}
let bgk='';
function draw(){const foc""")
r("document.activeElement?.dataset?.k","document.activeElement&&document.activeElement.dataset?document.activeElement.dataset.k:''") if s.count("document.activeElement?.dataset?.k")==1 else None
r("s.classList.toggle('day',st.day);s.style.setProperty('--a',C[st.c][0]);s.style.setProperty('--d',C[st.c][1]);","F=rowsF();s.classList.toggle('day',st.day);document.documentElement.style.setProperty('--a',C[st.c][0]);document.documentElement.style.setProperty('--d',C[st.c][1]);const bk=st.b+''+st.day+st.c+foto.length;if(bk!=bgk){bgk=bk;$('bgs').innerHTML=back(B[st.b][0],st.day)}")
r("(panel?sheet():home(","(panel=='apps'?drawer():panel?sheet():home(")
r("if(foc)s.querySelector(`[data-k=\"${foc}\"]`)?.focus()}","if(foc){const e=s.querySelector(`[data-k=\"${foc}\"]`);e&&e.focus()}}")
i=s.index("function act(k){"); j=s.index("</script></body>")
s=s[:i]+"""const closeAll=()=>{panel='';open=-1;pick=null;diagOn=false;volOn=false;toast=''};
function choose(g,i){loadApps();pick=[g,i];panel='apps';page=0}
function act(k,hold){toast='';volOn=false;
 if(k.startsWith('p:')){panel=k.slice(2);open=-1;diagOn=false}
 else if(k.startsWith('s:'))Rumo.sys(k.slice(2));else if(k=='voice')Rumo.sys('voice');
 else if(k=='d1'||k=='d0')diagOn=k=='d1';else if(k=='trip'){Rumo.resetTrip();trip={d:0,t:0,m:0,max:0};say('Viagem reposta')}
 else if(k=='pg+')page++;else if(k=='pg-')page--;
 else if(k[0]=='a'){const i=+k.slice(1);if(pick){slots[pick[0]][pick[1]]=i?apps[i-1][1]:'';put('slots',slots);const g=pick[0];closeAll();if(g<5)open=g}else{const c=apps[i][1];closeAll();Rumo.launch(c)}}
 else if(k[0]=='o'){const i=+k.slice(1),own=panel=='b'&&i==7?'foto':panel=='l'&&i==23?'logo':'';if(own){alvo=own;$('ph').click()}if(!own||(own=='foto'?foto:logo)){st[panel]=i;if(panel=='l')st.m=8}save()}
 else if(k=='f5'){loadApps();panel='apps';page=0;open=-1}
 else if(k[0]=='f')open=open==+k[1]?-1:+k[1];else if(k=='close')closeAll();else if(k=='mid')turn(1);
 else if(k[0]=='x'){const g=open>=0?open:6,i=+k[1],c=slots[g][i];if(hold||!lab(c))choose(g,i);else{open=-1;Rumo.launch(c)}}
 else if(k=='day'){st.day=!st.day;save()}else{Rumo.media(k);if(k=='play')play=!play;setTimeout(refresh,400)}draw()}
// O ecrã é redesenhado com frequência, por isso o toque é seguido pela chave do botão e não pelo elemento.
let dn=null,ht;const keyAt=e=>{const t=document.elementFromPoint(e.clientX,e.clientY),b=t&&t.closest&&t.closest('[data-k]');return b?b.dataset.k:''};
addEventListener('pointerdown',e=>{const r=s.getBoundingClientRect(),z=Math.min(r.width/1920,r.height/720),x=(e.clientX-r.left-r.width/2)/z;dn={k:keyAt(e),x:e.clientX,c:Math.abs(x)<210};clearTimeout(ht);if(dn.k[0]=='x')ht=setTimeout(()=>{if(dn){const k=dn.k;dn=null;act(k,true)}},650)});
addEventListener('pointerup',e=>{clearTimeout(ht);const d=dn;dn=null;if(!d)return;const m=e.clientX-d.x;
 if(Math.abs(m)>50){if(panel=='apps'){page+=m<0?1:-1;draw()}else if(!panel&&open<0&&d.c){turn(m<0?1:-1);draw()}return}
 if(d.k&&keyAt(e)==d.k)act(d.k)});
addEventListener('pointercancel',()=>{clearTimeout(ht);dn=null});addEventListener('contextmenu',e=>e.preventDefault());
s.onkeydown=e=>{const b=e.target.closest('[data-k]');if(b&&(e.key=='Enter'||e.key==' ')){e.preventDefault();act(b.dataset.k)}};
$('ph').onchange=e=>{const f=e.target.files[0];e.target.value='';if(!f)return;const u=URL.createObjectURL(f),im=new Image(),a=alvo;
 im.onload=()=>{const q=Math.min(1,(a=='foto'?1920:512)/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=im.width*q;c.height=im.height*q;c.getContext('2d').drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(u);
  const d=a=='foto'?c.toDataURL('image/jpeg',.85):c.toDataURL('image/png');if(a=='foto'){foto=d;st.b=7}else{logo=d;st.l=23;st.m=8}bgk='';save();if(!put(a,d))say('Imagem demasiado grande para guardar');draw()};
 im.onerror=()=>{say('Não consegui abrir a imagem');draw()};im.src=u};
// chamadas pela parte Android
function goHome(){closeAll();draw()}
function onVol(v,m){vol=v;vmax=m||30;clearTimeout(vt);if(panel){if(!diagOn)say('Volume '+v)}else{toast='';volOn=true;vt=setTimeout(()=>{volOn=false;draw()},2000)}draw()}
function onGps(v,h){if(v<1.5)v=0;const ch=spd===null||Math.round(v)!=Math.round(spd)||Math.abs(h-head)>1;spd=v;gpsAt=Date.now();if(h>=0&&v>3)head=h;if(ch)mini()}
function onWeather(w){w.at=Date.now();WX=w;put('wx',w);draw()}
const mini=()=>{const e=$('ce');if(e&&!volOn&&!panel&&open<0)e.innerHTML=centre(M[st.m][0])};
let sig='';
function refresh(){SY=JSON.parse(Rumo.state());if(spd!==null&&Date.now()-gpsAt>8000)spd=null;if(SY.trip){trip=SY.trip;mov=SY.mov}
 const m=SY.media;play=!!(m&&m.playing);T[0][0]=m?m.title||lab2(m.pkg):'Nada a tocar';T[0][1]=m?m.artist:SY.listener?'Abre uma app de música':'Ativa no menu Sistema';
 const t=m?m.title+m.artist+m.art:'';if(t!=refresh.t){refresh.t=t;ar++}
 const g=JSON.stringify([Object.assign({},SY,{trip:0,mov:0}),wok(),park(),new Date().getMinutes(),spd===null],(k,v)=>k=='p'?Math.round(v*50):v);if(g!=sig){sig=g;draw()}else if(diagOn)draw();else if(M[st.m][0]=='rel'||M[st.m][0]=='via')mini()}
const lab2=p=>{const a=apps.find(x=>x[1].startsWith(p+'/'));return a?a[0]:'A tocar'};
loadApps();if(!slots)auto();refresh();draw();setInterval(refresh,1000);
const wget=()=>{if(!WX||Date.now()-WX.at>30*6e4)Rumo.weather()};setTimeout(wget,4000);setInterval(wget,6e4);
"""+s[j:]
# volume: escala do próprio rádio
r("vol*260/30","Math.min(1,vol/vmax)*260")
cut("const setVol=","const core=","")
r('<clipPath id="ip">','<clipPath id="ca"><rect x="760" y="160" width="400" height="400" rx="80"/></clipPath><clipPath id="ip">')
# ---- mais estilos
r("const S=[['ios','Tipo iPhone'],['vidro','Vidro'],['classico','Clássico'],['minimo','Mínimo']];","const S=[['ios','Tipo iPhone'],['vidro','Vidro'],['classico','Clássico'],['minimo','Mínimo'],['painel','Painel'],['lateral','Lateral'],['tres','Três mostradores'],['neon','Néon']];")
r("['s',4]","['s',8]")
r("three?640:lo","three?440:lo"); r("three?240:lo","three?165:lo"); r("three?300+i%2*680:lo","three?44+i%4*464:lo"); r("three?130+(i>>1)*294:lo","three?150+(i>>2)*262:lo")
r("function home(sk,bk,mk,op){","""// Estes estilos não usam desfoque, por isso são os mais leves para o rádio.
const lados=mk=>[mk=='vel'?'rel':'vel',mk=='mus'?'tem':'mus'];
function extra(sk,bk,mk,op){const now=new Date(),fr=st.day?'#fff':'#05060a',sh='class="sh"';
 const R=(x,y,w,h,q,o='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" ${o}/>`,P=(x,y,w,h,q=40)=>R(x,y,w,h,q,'fill="url(#g)" stroke="var(--l)" stroke-width="1.5"');
 const hora=now.toLocaleTimeString('pt-PT',{hour:'2-digit',minute:'2-digit'}),dia=now.toLocaleDateString('pt-PT',{weekday:'long',day:'numeric',month:'long'});
 const estados=y=>(SY.listener?ic('bell',1380,y-10,38,'t')+tx(SY.notif,1406,y,30,sh):'')+ic('sat',1484,y-10,38,'t')+tx(SY.fix?SY.sats:'Sem GPS',1512,y,30,sh)+(SY.bt?ic('bt',1674,y-10,38,'t'):'')+tx(SY.net||'Sem rede',1808,y,30,'text-anchor="end" '+sh,600)+ic('sig',1844,y-14,42,'t');
 const pil=(k,t,i,x,y,w,z)=>btn(k,t,R(x,y,w,z,z/2,'class="f" fill="url(#g)" stroke="var(--l)" stroke-width="1.5"')+ic(i,x+42,y+z/2,36,'t')+tx(t,x+70,y+z/2+10,29,'',600));
 const voz=(x,y,w,z)=>pil('voice','Voz','mic',x,y,w,z),dn=(x,y,w,z)=>pil('day',st.day?'Noite':'Dia',st.day?'moon':'sun',x,y,w,z),pers=(x,y,w,z)=>pil('p:b','Personalizar','set',x,y,w,z);
 const est=(x,y,w,z)=>R(x,y,w,z,z/2,'fill="url(#g)" stroke="var(--l)" stroke-width="1.5"')+R(x+22,y+z/2-20,40,40,12,'fill="#0a63e6"')+tx('P',x+42,y+z/2+10,29,mw,700)+tx(park(),x+76,y+z/2+10,29);
 const mostra=(x,y,q,b)=>`<g transform="translate(${x} ${y}) scale(${q}) translate(-960 -360)">${b}</g>`;
 const capa=(x,y,z)=>`<svg x="${x}" y="${y}" width="${z}" height="${z}" viewBox="760 160 400 400">${R(760,160,400,400,80,'fill="url(#al)"')}<circle cx="960" cy="330" r="82" fill="#fff" opacity=".85"/><path d="M760 350Q860 290 960 345T1160 330V480A80 80 0 0 1 1080 560H840A80 80 0 0 1 760 480Z" fill="${T[tr][3]}"/>${cover(760,160,400,'ca')}</svg>`;
 const cmd=(x,y,d,z)=>[['prev','Anterior',x-d],['play',play?'Pausa':'Tocar',x],['next','Seguinte',x+d]].map(([k,l,a])=>btn(k,l,`<circle class="f" cx="${a}" cy="${y}" r="${z}" fill="${k=='play'?'var(--a)':'transparent'}"/>${ic(k=='play'&&play?'pause':k,a,y,z,k=='play'?'':'t so')}`)).join('');
 const barra=(x,y,w)=>R(x,y,w,7,3.5,'fill="var(--l)"')+(prog()>.01?R(x,y,w*Math.min(1,prog()),7,3.5,'fill="var(--a)"'):'');
 const app=(i,x,y,z)=>{const f=F[i],on=i===op;return btn('f'+i,f[1],R(x-z/2,y-z/2,z,z,z*.27,`class="f" fill="url(#k${i})" stroke="${on?'#fff':'#ffffff55'}" stroke-width="${on?6:2}"`)+ic(f[0],x,y,z*.58,'so2')+tx(f[1],x,y+z/2+36,27,mid+' class="w lb"',600))};
 const tempo=(x,y,g)=>{if(!wok())return ic('cloud',x+70,y+70,100,'t')+tx('Sem meteorologia',x+150,y+64,32,'',600)+tx('Precisa de GPS e internet',x+150,y+104,25,'class="m"');const w=wx(WX.current.weather_code);return ic(w[0],x+56,y+52,100,'c')+tx(deg(WX.current.temperature_2m),x+130,y+80,84,'',300)+tx(w[1],x+290,y+46,29,'',600)+tx('Máx. '+deg(WX.daily.temperature_2m_max[0])+', mín. '+deg(WX.daily.temperature_2m_min[0]),x+290,y+82,24,'class="m"')+(g?[1,2,3].map((i,j)=>tx(wd(i),x+86+j*180,y+156,26,mm)+ic(wx(WX.daily.weather_code[i])[0],x+86+j*180,y+202,52,'t')+tx(deg(WX.daily.temperature_2m_max[i]),x+86+j*180,y+262,30,mid,600)).join(''):'')};
 let h=mute?back(bk,st.day):'';const c=core(mk,op),disco=`<circle cx="960" cy="360" r="212" fill="url(#q)" stroke="url(#r)" stroke-width="5"/>`;
 if(sk=='painel'){h+=tx(hora,64,82,54,sh,600)+tx(dia,226,80,30,sh)+estados(80)+P(40,116,640,350,48)+capa(72,148,176)+tx(cutt(T[tr][0],17),276,204,36,'',600)+tx(cutt(T[tr][1],24),276,246,27,'class="m"')+barra(276,286,372)+cmd(360,396,130,44)
   +P(1240,116,640,350,48)+tempo(1276,144,1)+P(340,500,1240,186,56)+[0,1,2,3,4,5].map(i=>app(i,450+i*204,570,104)).join('')+voz(40,500,276,84)+dn(40,602,276,84)+est(1604,500,276,84)+pers(1604,602,276,84)+mostra(960,292,.86,disco+c)}
 else if(sk=='lateral'){h+=mostra(344,360,1.42,disco+c)+tx(hora,700,84,54,sh,600)+tx(dia,862,82,30,sh)+estados(82)+P(690,116,586,216)+capa(714,140,168)+tx(cutt(T[tr][0],16),906,186,32,'',600)+tx(cutt(T[tr][1],22),906,222,25,'class="m"')+barra(906,242,340)+cmd(1076,290,104,30)+P(1294,116,586,216)+tempo(1322,162)
   +F.map((f,i)=>{const x=690+i*201.6,on=i===op;return btn('f'+i,f[1],R(x,352,182,216,40,`class="f" fill="url(#k${i})" stroke="${on?'#fff':'#ffffff55'}" stroke-width="${on?6:2}"`)+ic(f[0],x+91,440,88,'so2')+tx(f[1],x+91,534,28,mid+' class="w"',600))}).join('')+voz(690,592,200,84)+est(906,592,370,84)+dn(1294,592,230,84)+pers(1540,592,340,84)}
 else if(sk=='tres'){const l=lados(mk),d=(k,x,n,t)=>mostra(x,308,.86,disco+(n=='play'?btn('play',t,`<circle class="f" cx="960" cy="360" r="205" fill="transparent"/><g id="${mute?'':'lado1'}">${centre(k)}</g>`):`<g id="${mute?'':'lado0'}">${centre(k)}</g>`));
   h+=tx(hora,64,82,54,sh,600)+tx(dia,226,80,30,sh)+estados(80)+d(l[0],330)+(l[1]=='mus'?d('mus',1590,'play',play?'Pausa':'Tocar'):mostra(1590,308,.86,disco+`<g id="${mute?'':'lado1'}">${centre(l[1])}</g>`))+mostra(960,340,1.24,disco+c)+[0,1,2].map(i=>app(i,170+i*160,592,100)).join('')+[3,4,5].map(i=>app(i,1430+(i-3)*160,592,100)).join('')+voz(636,624,150,66)+dn(802,624,176,66)+pers(994,624,290,66)}
 else{const g=(d,q=1)=>[[22,.10],[12,.22],[4,1]].map(([w,o])=>`<path d="${d}" fill="none" stroke="var(--a)" stroke-width="${w*q}" opacity="${o}"/>`).join(''),anel=r=>`M${960-r} 360a${r} ${r} 0 1 1 ${2*r} 0a${r} ${r} 0 1 1 ${-2*r} 0Z`;
   h+=rc(-2000,-1500,6000,4000,fr,`opacity="${st.day?.6:.62}"`)+tx(hora,X,92,60,mid+' '+sh,600)+tx(dia,64,80,30,sh)+estados(80);
   F.forEach((f,i)=>{const L=i<3,y=122+i%3*152,x=L?48:1322,on=i===op,q=L?544:1376,z=63,d=`M${x+z} ${y}h${550-2*z}a${z} ${z} 0 0 1 0 ${2*z}h${2*z-550}a${z} ${z} 0 0 1 0 ${-2*z}Z`;
    h+=btn('f'+i,f[1],`<path class="f" d="${d}" fill="${fr}" opacity="${on?.95:.6}"/>${g(d,on?1.5:.8)}${ic(f[0],L?x+478:x+72,y+63,66,'c')}${tx(f[1],L?x+52:x+498,y+60,38,L?'':'text-anchor="end"',600)}${tx(i==2&&SY.media?cutt(T[tr][0],20):f[2],L?x+52:x+498,y+96,25,'class="m" '+(L?'':'text-anchor="end"'))}`)});
   h+=`<circle cx="960" cy="360" r="222" fill="url(#q)"/>`+g(anel(222),1.6)+c+cmd(960,650,130,42)+voz(48,602,170,78)+est(234,602,364,78)+dn(1322,602,210,78)+pers(1548,602,324,78)}
 return h}
function home(sk,bk,mk,op){if(['painel','lateral','tres','neon'].includes(sk))return extra(sk,bk,mk,op);""")
r("c:Math.abs(x)<210}","c:dn0=='mid'||S[st.s][0]!='lateral'&&Math.abs(x)<210}"); r("dn={k:keyAt(e),x:e.clientX","dn0=keyAt(e);dn={k:dn0,x:e.clientX"); r("let dn=null,ht;","let dn=null,dn0='',ht;")
r("e.innerHTML=centre(M[st.m][0])};","e.innerHTML=centre(M[st.m][0]);if(S[st.s][0]=='tres'&&!panel)lados(M[st.m][0]).forEach((k,i)=>{const e=$('lado'+i);if(e)e.innerHTML=centre(k)})};")
r("M[st.m][0]=='via')mini()","M[st.m][0]=='via'||S[st.s][0]=='tres')mini()")
# conta e iPhone
COMUM="""const NOMES={fundo:['b',B,0],centro:['m',M,0],marca:['l',LG,0],estilo:['s',S,0],cor:['c',C,2]};let fotoV=get('fotoV',foto?1:0),logoV=get('logoV',logo?1:0);
const valores=()=>{const r={dia:st.day,foto:fotoV,logo:logoV,atalhos:slots&&JSON.parse(JSON.stringify(slots))};for(const k in NOMES){const[a,l,i]=NOMES[k];r[k]=l[st[a]][i]}return r};
const aplicar=n=>{for(const k in n){const v=n[k];if(NOMES[k]){const[a,l,i]=NOMES[k],j=l.findIndex(x=>x[i]===v);if(j>=0)st[a]=j}else if(k=='dia')st.day=!!v;else if(k=='atalhos'&&Array.isArray(v)&&v.length==7&&v.every((g,i)=>i==5||Array.isArray(g)&&g.length==4&&g.every(c=>typeof c=='string'))){slots=JSON.parse(JSON.stringify(v));put('slots',slots)}}save();draw()};
const porImagem=(k,v,d)=>{if(typeof d!='string'||!/^data:image\\/(png|jpeg);base64,[A-Za-z0-9+\\/=]+$/.test(d)||!put(k,d))return false;put(k+'V',v);if(k=='foto'){foto=d;fotoV=v}else{logo=d;logoV=v}bgk='';draw();return true};
"""
r("const save=()=>{try{localStorage.launcher2=JSON.stringify(st)}catch{}};","const save=()=>{try{localStorage.launcher2=JSON.stringify(st)}catch(e){}Sinc.avisar()};")
r("let bgk='';\n","let bgk='';\n"+COMUM)
r("put('slots',slots);const g=pick[0]","put('slots',slots);Sinc.avisar();const g=pick[0]")
cut("const q=Math.min(1,(a=='foto'","im.onerror","""URL.revokeObjectURL(u);const v=Date.now(),d=reduzir(im,a=='foto'?1920:512,a=='foto');if(porImagem(a,v,d)){if(a=='foto')st.b=7;else{st.l=23;st.m=8}save()}else say('Imagem demasiado grande para guardar');draw()};
 """)
r("[['d1','Diagnóstico'],['s:settings','Definições do rádio'],['trip','Repor viagem']]","[['conta',Sinc.quem()?'Conta ligada':'Ligar ao iPhone'],['d1','Diagnóstico'],['s:settings','Definições do rádio'],['trip','Repor viagem']]")
r('x="${x0+i*620}" y="572" width="592"','x="${x0+i*464}" y="572" width="440"')
r("tx(t,x0+296+i*620,630","tx(t,x0+220+i*464,630")
r("const closeAll=()=>{panel=''","const closeAll=()=>{$('cx').hidden=true;panel=''")
r(" else if(k=='pg+')"," else if(k=='conta')conta();\n else if(k=='pg+')")
r('<input id="ph"','<div id="cx" hidden></div><input id="ph"')
r(".mute{pointer-events:none}","""#cx{position:fixed;top:0;left:0;right:0;bottom:0;z-index:2;background:#0b0c10;overflow:auto;padding:3vh 0;font-size:24px;line-height:1.35}#cx[hidden]{display:none}#cx form{width:800px;max-width:92%;margin:auto}#cx h2{font-size:34px;margin:0 0 6px}#cx p{margin:0 0 16px;color:#c3c2ca;max-width:none}
#cx input{display:block;width:100%;height:64px;margin:0 0 12px;padding:0 20px;font:inherit;color:#fff;background:#1d1f27;border:1px solid #55525a;border-radius:16px}#cx button{height:64px;border-radius:32px;padding:0 34px;margin:0 12px 0 0}#cx .ok{background:#c91b26;border-color:#c91b26}#cx button:disabled{opacity:.5}
.mute{pointer-events:none}""")
r("loadApps();if(!slots)auto();","""// ---- conta
function conta(m){const c=$('cx'),q=Sinc.quem(),h=Sinc.ler('quando',0);c.hidden=false;
 c.innerHTML=q?`<form><h2>Ligado como ${esc(q)}</h2><p>O que escolheres no OnDash do iPhone aparece aqui, e o que mudares aqui aparece lá. A lista de apps deste rádio também vai para a tua conta, para escolheres os atalhos no iPhone.</p><p id="conta-ca">${esc(m||(Sinc.estado()?Sinc.explicar(Sinc.estado()):h?'Atualizado às '+new Date(h).toLocaleTimeString('pt-PT',{hour:'2-digit',minute:'2-digit'}):'A atualizar'))}</p><button type="button" class="ok" id="conta-c1">Atualizar agora</button><button type="button" id="conta-c2">Terminar sessão</button><button type="button" id="conta-c0">Fechar</button></form>`
 :`<form><h2>Ligar ao iPhone</h2><p>Entra com a mesma conta do Norteo e do Alô.</p><input id="conta-cn" placeholder="Nome ou e-mail" aria-label="Nome ou e-mail" autocomplete="username" autocapitalize="off" autocorrect="off" spellcheck="false" required><input id="conta-cp" type="password" placeholder="Palavra-passe" aria-label="Palavra-passe" autocomplete="current-password" required><p id="conta-ca" role="status">${esc(m||'A lista de apps deste rádio também vai para a tua conta, para escolheres os atalhos no iPhone.')}</p><button class="ok" id="conta-c3">Entrar</button><button type="button" id="conta-c0">Fechar</button></form>`;
 $('conta-c0').onclick=()=>{c.hidden=true;draw()};
 if(q){$('conta-c1').onclick=()=>{$('conta-ca').textContent='A atualizar';Sinc.correr()};$('conta-c2').onclick=()=>{Sinc.sair();conta('Sessão terminada. As definições ficam neste rádio.')}}
 else c.firstChild.onsubmit=e=>{e.preventDefault();$('conta-c3').disabled=true;$('conta-ca').textContent='A entrar';Sinc.entrar($('conta-cn').value,$('conta-cp').value).then(()=>{conta();Sinc.correr()},x=>{$('conta-c3').disabled=false;$('conta-ca').textContent=Sinc.explicar(x.message)})}}
const icone=c=>new Promise(ok=>{const i=new Image();i.onload=()=>{const k=document.createElement('canvas');k.width=k.height=72;k.getContext('2d').drawImage(i,0,0,72,72);ok(k.toDataURL('image/png'))};i.onerror=()=>ok('');i.src='icon/'+encodeURI(c)});
Sinc.ligar({carro:true,valores,aplicar,porImagem,imagem:k=>k=='foto'?foto:logo,
 depois:async d=>{const o={},l=JSON.stringify(apps);
  if(l!==Sinc.ler('apps','')){const ic={};let n=0;for(const a of apps){const x=await icone(a[1]);n+=x.length+a[1].length;if(n>700000)break;ic[a[1]]=x}o.apps=apps;o.icones=ic}
  if(d.mudado&&d.mudado!==Sinc.ler('recebido',0))o.recebido=d.mudado;
  if(Object.keys(o).length){await Sinc.gravar('ondash-carro',o);if(o.apps)Sinc.guardar('apps',l);if(o.recebido)Sinc.guardar('recebido',o.recebido)}},
 mudou:()=>{if(!$('cx').hidden&&Sinc.quem())conta()}});
setInterval(()=>{if(!document.hidden){loadApps();Sinc.correr()}},6e4);setTimeout(Sinc.correr,3000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)setTimeout(Sinc.correr,1500)});
loadApps();if(!slots)auto();""")
r("<script>\n","<script>\n"+open('sinc.js').read()+"\n")
s=re.sub(r"\.bar\{.*\n|^header,.*\n|^h1\{.*\n","",s,flags=re.M)
assert '?.' not in re.sub(r'\?\.\d','',s) and '??' not in s
open('assets/index.html','w').write(s)
