import re
s=open('base.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# página
cut('<title>','<style>','<title>OnHorizon</title>\n<meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no">\n')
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
 return [['home','Ecrã principal','Abrir o OnHorizon quando o rádio liga e no botão Home',SY.home],['listener','Música e notificações','Mostrar e controlar a música que está a tocar',SY.listener],['overlay','Volume sobre outras apps','Mostrar o volume quando estás no Waze, por exemplo',SY.overlay],['gps','Localização','Velocidade, bússola, viagem e meteorologia',SY.gps]].map(([k,t,d,on],i)=>{const y=132+i*106;return btn('s:'+k,t,`<rect class="f" x="${x0}" y="${y}" width="1832" height="94" rx="24" fill="url(#g)" stroke="var(--l)"/>${tx(t,x0+36,y+42,32,'',600)}${tx(d,x0+36,y+76,25,'class="m"')}<rect x="1620" y="${y+17}" width="226" height="60" rx="30" fill="${on?'var(--l)':'var(--a)'}"/>${tx(on?'Ativo':'Ativar',1733,y+58,28,on?mid:mw,600)}`)}).join('')+[['d1','Diagnóstico'],['s:settings','Definições do rádio'],['trip','Repor viagem']].map(([k,t],i)=>btn(k,t,`<rect class="f" x="${x0+i*620}" y="572" width="592" height="94" rx="24" fill="url(#g)" stroke="var(--l)"/>${tx(t,x0+296+i*620,630,32,mid,600)}`)).join('')}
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
r("const S=[['ios','Tipo iPhone'],['vidro','Vidro'],['classico','Clássico'],['minimo','Mínimo']];","const S=[['ios','Tipo iPhone'],['vidro','Vidro'],['classico','Clássico'],['minimo','Mínimo'],['painel','Painel'],['lateral','Lateral'],['tres','Três mostradores'],['neon','Néon'],['duplo','Dois mostradores'],['barra','Barra'],['mosaico','Mosaico'],['relogio','Relógio grande'],['norteo','Relógio e Norteo']];")
r("['s',4]","['s',13]")
r("three?640:lo","three?336:lo"); r("three?240:lo","three?126:lo"); r("three?300+i%2*680:lo","three?54+i%5*369:lo"); r("three?130+(i>>1)*294:lo","three?142+(i/5|0)*190:lo")
r("function home(sk,bk,mk,op){","""// Estes estilos não usam desfoque, por isso são os mais leves para o rádio.
const lados=mk=>[mk=='vel'?'rel':'vel',mk=='mus'?'tem':'mus'];
function extra(sk,bk,mk,op){const now=new Date(),fr=st.day?'#fff':'#05060a',sh='class="sh"';
 const R=(x,y,w,h,q,o='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" ${o}/>`,P=(x,y,w,h,q=40)=>R(x,y,w,h,q,'fill="url(#g)" stroke="var(--l)" stroke-width="1.5"');
 const hora=now.toLocaleTimeString('pt-PT',{hour:'2-digit',minute:'2-digit'}),dia=now.toLocaleDateString('pt-PT',{weekday:'long',day:'numeric',month:'long'});
 const estados=(y,dx=0)=>`<g transform="translate(${dx} 0)">`+(SY.listener?ic('bell',1380,y-10,38,'t')+tx(SY.notif,1406,y,30,sh):'')+ic('sat',1484,y-10,38,'t')+tx(SY.fix?SY.sats:'Sem GPS',1512,y,30,sh)+(SY.bt?ic('bt',1674,y-10,38,'t'):'')+tx(SY.net||'Sem rede',1808,y,30,'text-anchor="end" '+sh,600)+ic('sig',1844,y-14,42,'t')+'</g>';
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
 else if(sk=='duplo'||sk=='relogio'){const doca=P(340,556,1240,152,48)+[0,1,2,3,4,5].map(i=>app(i,450+i*204,616,88)).join('')+voz(40,556,276,70)+dn(40,638,276,70)+est(1604,556,276,70)+pers(1604,638,276,70);
  if(sk=='duplo')h+=mostra(320,298,1.16,disco+`<g id="${mute?'':'lado0'}">${centre(lados(mk)[0])}</g>`)+mostra(1600,298,1.16,disco+c)+estados(74,-665)+tx(hora,X,192,112,mid+' '+sh,600)+tx(dia,X,240,30,mid+' '+sh)+P(610,272,700,254)+capa(636,298,132)+tx(cutt(T[tr][0],22),794,340,34,'',600)+tx(cutt(T[tr][1],30),794,378,26,'class="m"')+barra(794,404,488)+cmd(960,474,130,38)+doca;
  else h+=tx(hora,56,316,330,sh+' letter-spacing="-8"',500)+tx(dia,68,392,42,sh)+estados(488,-1306)+mostra(1560,290,1.1,disco+c)+capa(640,424,104)+tx(cutt(T[tr][0],18),768,468,32,sh,600)+tx(cutt(T[tr][1],22),768,506,26,sh)+cmd(1190,476,84,36)+doca}
 else if(sk=='barra'){h+=P(24,24,164,672,48)+tx(hora,106,86,44,mid,600)+F.map((f,i)=>{const y=156+i*96,on=i===op;return btn('f'+i,f[1],R(64,y-42,84,84,23,`class="f" fill="url(#k${i})" stroke="${on?'#fff':'#ffffff55'}" stroke-width="${on?6:2}"`)+ic(f[0],106,y,48,'so2'))}).join('')
   +mostra(512,320,1.32,disco+c)+voz(212,628,150,68)+dn(374,628,172,68)+pers(558,628,270,68)+tx(dia,852,82,34,sh,600)+estados(82)+P(844,116,1036,262)+capa(872,144,206)+tx(cutt(T[tr][0],28),1108,190,40,'',600)+tx(cutt(T[tr][1],34),1108,232,29,'class="m"')+barra(1108,258,740)+cmd(1478,324,150,42)
   +P(844,398,1036,298)+tempo(880,414,1)+est(1486,426,362,72)}
 else if(sk=='norteo'){const cheio=op>=0||volOn&&!mute;
  h+=(cheio?mostra(376,268,1.12,disco+c):estados(70,-1316)+ceu(620,70,34)+tx(hora,376,250,200,mid+' '+sh,500)+tx(now.toLocaleDateString('pt-PT',{weekday:'short',day:'numeric',month:'long'}),64,314,31,sh)+pq(466,314)+P(40,344,672,146)+capa(58,362,110)+tx(cutt(T[tr][0],15),188,410,30,'',600)+tx(cutt(T[tr][1],19),188,446,25,'class="m"')+cmd(584,417,84,34))
   +F.map((f,i)=>{const x=90+i*114.4,on=i===op;return btn('f'+i,f[1],R(x-46,512,92,92,25,`class="f" fill="url(#k${i})" stroke="${on?'#fff':'#ffffff55'}" stroke-width="${on?6:2}"`)+ic(f[0],x,558,52,'so2'))}).join('')
   +voz(40,626,150,68)+dn(202,626,176,68)+pers(390,626,322,68)
   +R(736,24,1160,672,30,`${mute?'':'id="mapa"'} fill="#23252b" stroke="var(--l)" stroke-width="1.5"`)
   +(mute||!Rumo.mapa?`<g fill="none" stroke="#5b606c" stroke-width="14"><path d="M760 560 1180 330 1560 60M900 60 1240 420 1420 680M740 220 1870 470"/></g><path d="M1240 690 1180 330 1560 60" fill="none" stroke="#3b8cff" stroke-width="20" stroke-linejoin="round"/><circle cx="1205" cy="480" r="30" fill="#3b8cff" stroke="#fff" stroke-width="8"/>`+tx('Norteo',1316,620,54,mw,600):tx('A abrir o Norteo',1316,370,34,mw))}
 else if(sk=='mosaico'){const Q=(x,y,w,z,f='url(#g)')=>R(x,y,w,z,10,`fill="${f}"`),B1=(k,t,x,y,w,z,b,f)=>btn(k,t,R(x,y,w,z,10,`class="f" fill="${f||'url(#g)'}"`)+b);
  h+=Q(40,40,440,314,'var(--a)')+tx(hora,68,164,124,'class="w"',600)+tx(dia,68,214,27,'class="w"')+'<g style="--t:#fff">'+rede(84,274,'class="w"',.77)+'</g>'+tx('Parado: '+park(),68,318,27,'class="w"')
   +Q(40,366,440,314)+capa(64,390,120)+tx(cutt(T[tr][0],15),204,440,32,'',600)+tx(cutt(T[tr][1],19),204,478,26,'class="m"')+barra(64,542,392)+cmd(260,614,124,44)+Q(492,40,640,640)+mostra(812,360,1.4,disco+c)
   +F.map((f,i)=>{const x=1144+i%3*249.5,y=40+(i/3|0)*220,on=i===op;return btn('f'+i,f[1],R(x,y,237,208,10,`class="f" fill="url(#k${i})" ${on?'stroke="#fff" stroke-width="6"':''}`)+ic(f[0],x+118,y+84,88,'so2')+tx(f[1],x+118,y+178,29,mid+' class="w"',600))}).join('')
   +Q(1144,480,361,200)+(wok()?ic(wx(WX.current.weather_code)[0],1212,554,88,'c')+tx(deg(WX.current.temperature_2m),1276,582,76,'',300)+tx(cutt(wx(WX.current.weather_code)[1],20),1170,646,28,'',600):ic('cloud',1212,554,88,'t')+tx('Sem meteorologia',1170,646,28,'',600))
   +B1('p:b','Personalizar',1517,480,363,94,ic('set',1570,527,42,'t')+tx('Personalizar',1608,538,31,'',600))+B1('day',st.day?'Noite':'Dia',1517,586,175.5,94,ic(st.day?'moon':'sun',1558,633,38,'t')+tx(st.day?'Noite':'Dia',1590,643,28,'',600))+B1('voice','Voz',1704.5,586,175.5,94,ic('mic',1746,633,38,'t')+tx('Voz',1778,643,28,'',600))}
 else{const g=(d,q=1)=>[[22,.10],[12,.22],[4,1]].map(([w,o])=>`<path d="${d}" fill="none" stroke="var(--a)" stroke-width="${w*q}" opacity="${o}"/>`).join(''),anel=r=>`M${960-r} 360a${r} ${r} 0 1 1 ${2*r} 0a${r} ${r} 0 1 1 ${-2*r} 0Z`;
   h+=rc(-2000,-1500,6000,4000,fr,`opacity="${st.day?.6:.62}"`)+tx(hora,X,92,60,mid+' '+sh,600)+tx(dia,64,80,30,sh)+estados(80);
   F.forEach((f,i)=>{const L=i<3,y=122+i%3*152,x=L?48:1322,on=i===op,q=L?544:1376,z=63,d=`M${x+z} ${y}h${550-2*z}a${z} ${z} 0 0 1 0 ${2*z}h${2*z-550}a${z} ${z} 0 0 1 0 ${-2*z}Z`;
    h+=btn('f'+i,f[1],`<path class="f" d="${d}" fill="${fr}" opacity="${on?.95:.6}"/>${g(d,on?1.5:.8)}${ic(f[0],L?x+478:x+72,y+63,66,'c')}${tx(f[1],L?x+52:x+498,y+60,38,L?'':'text-anchor="end"',600)}${tx(i==2&&SY.media?cutt(T[tr][0],20):f[2],L?x+52:x+498,y+96,25,'class="m" '+(L?'':'text-anchor="end"'))}`)});
   h+=`<circle cx="960" cy="360" r="222" fill="url(#q)"/>`+g(anel(222),1.6)+c+cmd(960,650,130,42)+voz(48,602,170,78)+est(234,602,364,78)+dn(1322,602,210,78)+pers(1548,602,324,78)}
 return h}
function home(sk,bk,mk,op){if(['painel','lateral','tres','neon','duplo','barra','mosaico','relogio','norteo'].includes(sk))return extra(sk,bk,mk,op);""")
r("c:Math.abs(x)<210}","c:dn0=='mid'||!['lateral','duplo','barra','mosaico','relogio','norteo'].includes(S[st.s][0])&&Math.abs(x)<210}"); r("dn={k:keyAt(e),x:e.clientX","dn0=keyAt(e);dn={k:dn0,x:e.clientX"); r("let dn=null,ht;","let dn=null,dn0='',ht;")
r("e.innerHTML=centre(M[st.m][0])};","e.innerHTML=centre(M[st.m][0]);if(['tres','duplo'].includes(S[st.s][0])&&!panel)lados(M[st.m][0]).forEach((k,i)=>{const e=$('lado'+i);if(e)e.innerHTML=centre(k)})};")
r("M[st.m][0]=='via')mini()","M[st.m][0]=='via'||['tres','duplo'].includes(S[st.s][0]))mini()")
# ---- definições e atualizar, como nas outras apps
r("['y','Sistema']]","['y','Definições']]"); s=s.replace("no menu Sistema","nas Definições")
i=s.index(" return [['home','Ecrã principal'"); j=s.index("\nfunction drawer()")
s=s[:i]+"""const li=(k,t,d,b,i,on)=>{const x=x0+(i%2)*924,y=140+(i>>1)*124;return btn(k,t+', '+b,`<rect class="f" x="${x}" y="${y}" width="908" height="108" rx="26" fill="url(#g)" stroke="var(--l)"/>${tx(t,x+34,y+48,32,'',600)}${tx(cutt(d,48),x+34,y+84,25,'class="m"')}<rect x="${x+686}" y="${y+22}" width="196" height="64" rx="32" fill="${on?'var(--l)':'var(--a)'}"/>${tx(b,x+784,y+65,28,on?mid:mw,600)}`)};
 const q=Sinc.quem();return li('atualizar','OnHorizon '+VER,VMSG||(VNOVA?'Há uma versão nova: '+VNOVA:'Procurar uma versão nova'),'Atualizar',0,!VNOVA)+li('conta','Conta e iPhone',q?'Ligado como '+q:'A mesma conta do Norteo e do Alô',q?'Abrir':'Entrar',1,!!q)
 +[['home','Ecrã principal','Abrir ao ligar o rádio e no botão Home'],['listener','Música e notificações','Mostrar e controlar a música'],['overlay','Volume sobre outras apps','Também quando estás no Waze'],['gps','Localização','Velocidade, bússola, viagem e tempo']].map(([k,t,d],i)=>li('s:'+k,t,d,SY[k]?'Ativo':'Ativar',i+2,SY[k])).join('')
 +[['d1','Diagnóstico'],['s:settings','Definições do rádio'],['trip','Repor viagem']].map(([k,t],i)=>btn(k,t,`<rect class="f" x="${x0+i*616}" y="548" width="600" height="94" rx="26" fill="url(#g)" stroke="var(--l)"/>${tx(t,x0+300+i*616,606,32,mid,600)}`)).join('')}"""+s[j:]
r("const DG=()=>","""// versão nova: o balão avisa; "Agora não" cala-o para essa versão
let VNOVA='',VMSG='',calada='';const VER=Rumo.versao?Rumo.versao():'';
const VT={procurar:'A procurar',descarregar:'A descarregar',igual:'Já tens a versão mais recente',falhou:'Sem ligação. Tenta daqui a uns minutos.',recusada:'O rádio recusou. Instala pela página do OnHorizon.',autorizar:'Autoriza o OnHorizon a instalar e volta atrás',semmenu:'Falta autorizar apps desconhecidas no rádio',parado:'',nova:''};
window.onVersao=(e,n)=>{if(!(e in VT))return;if(n)VNOVA=n;if(e=='igual')VNOVA='';VMSG=VT[e];balao();if(panel=='y')draw()};
function balao(){const b=$('nova');b.hidden=!VNOVA||calada==VNOVA||!!panel;b.style.left=S[st.s][0]=='norteo'?'19.6%':'';$('nova-t').textContent=VMSG||'OnHorizon '+VNOVA+'. Demora só uns segundos.';$('nova-s').disabled=VMSG==VT.procurar||VMSG==VT.descarregar}
const DG=()=>""")
r(" else if(k=='pg+')"," else if(k=='atualizar'){if(Rumo.atualizar)Rumo.atualizar()}\n else if(k=='pg+')")
r('<input id="ph"','<div id="nova" role="status" hidden><b>Há uma versão nova</b><span id="nova-t"></span><div><button id="nova-s">Atualizar</button><button id="nova-n">Agora não</button></div></div><input id="ph"')
r(".mute{pointer-events:none}","""#nova{position:fixed;z-index:1;top:3vh;left:50%;width:29.2vw;margin-left:-14.6vw;padding:1.2vw 1.4vw;border-radius:1.6vw;background:var(--a);color:#fff;box-shadow:0 12px 40px #0009;font-size:1.3vw;line-height:1.3}#nova[hidden]{display:none}#nova b{display:block;font-size:1.6vw}#nova div{margin-top:.8vw;display:flex}
#nova button{flex:1;height:3.4vw;border-radius:1.7vw;font:600 1.35vw Saira,sans-serif;color:#fff;background:none;border:2px solid #fff;margin:0}#nova #nova-s{background:#fff;color:#111;margin-right:12px}
.mute{pointer-events:none}""")
r("function goHome(){closeAll();draw()}","function goHome(){closeAll();draw();balao()}")
r("setTimeout(refresh,400)}draw()}","setTimeout(refresh,400)}draw();balao()}")
r('y+H+(lo?31:42)','y+H+(lo?31:three?37:42)')
# o Norteo é uma página à parte, posta por cima deste retângulo
r("let sig='';","""let lugar='';
function porMapa(){if(!Rumo.mapa)return;const e=$('mapa'),usa=S[st.s][0]=='norteo';let q=usa?[0,0,0,0]:[0,0,-1,0];
 if(e&&!panel&&$('cx').hidden){const b=e.getBoundingClientRect(),d=devicePixelRatio||1;q=[b.left*d,b.top*d,b.width*d,b.height*d].map(Math.round)}
 const n=q.join();if(n!=lugar){lugar=n;Rumo.mapa(q[0],q[1],q[2],q[3])}}
addEventListener('resize',()=>setTimeout(porMapa,300));let sig='';""")
r('e&&e.focus()}}\nlet tm;','e&&e.focus()}porMapa()}\nlet tm;')
r('(toast?`<g class="mute">','(toast?`<g class="mute"${S[st.s][0]==\'norteo\'&&!panel?\' transform="translate(-584 0)"\':\'\'}>')
# ---- mais fundos (a foto fica no lugar 7, que já está guardado nos rádios)
r("['foto','A tua foto']]","['foto','A tua foto'],['aurora','Aurora boreal'],['dunas','Dunas'],['floresta','Floresta'],['espaco','Espaço'],['tunel','Túnel'],['ondas','Ondas'],['couro','Couro'],['degrade','Degradê'],['chuva','Chuva no vidro'],['circuito','Pista'],['ponte','Ponte'],['neve','Neve'],['tropical','Praia'],['retro','Retro'],['madeira','Madeira'],['preto','Liso']]")
r("['b',8]","['b',B.length]") # nunca um número fixo: cada fundo novo tem de ser aceite ao reabrir
r(" else if(k=='carbono')",""" else if(k=='aurora'){const q=rnd(41);h=rc(0,0,1920,720,`url(#${d?'aud':'aun'})`)+(d?'':Array.from({length:130},()=>`<circle cx="${q()*1920|0}" cy="${q()*460|0}" r="${(q()*1.6+.4).toFixed(1)}" fill="#fff" opacity="${(q()*.6+.2).toFixed(2)}"/>`).join(''));
  [[120,'#3df0a0',.5],[190,'#2bd4c4',.4],[70,'#9a6bff',.38]].forEach(([y,c,o],j)=>{for(let i=0;i<64;i++){const x=i*31-20,t=y+j*40+Math.sin(i/7+j*2)*70,l=150+Math.sin(i/3.1+j)*60;h+=`<path d="M${x} ${t+l|0}L${x+26} ${t-l|0}h34L${x+36} ${t+l|0}Z" fill="${c}" opacity="${(o*(d?.5:1)*(.16+.12*Math.sin(i/2.3+j))).toFixed(3)}"/>`}});
  h+=`<path d="M0 560 220 470 400 540 640 430 860 540 1100 450 1330 550 1560 440 1760 530 1920 480V720H0Z" fill="${d?'#8fa9bd':'#0d1a2c'}"/><path d="M0 640 300 570 620 640 980 580 1360 650 1700 585 1920 630V720H0Z" fill="${d?'#6f8ca3':'#070f1b'}"/>`}
 else if(k=='dunas')h=rc(0,0,1920,720,`url(#${d?'dud':'dun'})`)+`<circle cx="1440" cy="190" r="72" fill="${d?'#fff6df':'#ffe3b0'}" opacity=".95"/>`+[['M0 430Q360 330 760 440T1500 400T1920 430V720H0Z','#d98a55','#7a3a3c'],['M0 520Q420 390 900 520Q1300 620 1920 470V720H0Z','#c87443','#5a2734'],['M0 610Q300 560 700 620Q1220 700 1920 570V720H0Z','#ad5c35','#3b1a28']].map(([p,a,b])=>`<path d="${p}" fill="${d?a:b}"/>`).join('')+`<path d="M900 520Q1300 620 1920 470V500Q1300 660 900 520Z" fill="#000" opacity=".16"/><path d="M0 520Q420 390 900 520Q520 440 0 560Z" fill="#fff" opacity=".10"/>`;
 else if(k=='floresta'){const q=rnd(9);h=rc(0,0,1920,720,`url(#${d?'fod':'fon'})`);[[330,.55,'#7fa79a','#1f4038'],[430,.8,'#5b8a7a','#15302a'],[560,1.15,'#3c6a5a','#0b1c18']].forEach(([y,e,a,b],j)=>{const c=d?a:b;let p='';for(let x=-40;x<1960;x+=(46+q()*34)*e){const l=(150+q()*110)*e,w=34*e;let g=`M${x|0} ${y-l|0}`;for(let i=1;i<=4;i++)g+=`L${x+w*i/4|0} ${y-l+l*i/4|0}L${x+w*i/7|0} ${y-l+l*i/4-4|0}`;for(let i=4;i>=1;i--)g+=`L${x-w*i/7|0} ${y-l+l*i/4-4|0}L${x-w*i/4|0} ${y-l+l*i/4|0}`;p+=g+'Z'}
   h+=`<path d="${p}" fill="${c}"/>`+rc(0,y-6,1920,720-y+6,c)+rc(0,y-140,1920,300,'url(#nv)',`opacity="${j<2?.5:.15}"`)})}
 else if(k=='espaco'){const q=rnd(77);h=rc(0,0,1920,720,d?'#cdd6ea':'#05060f')+[[420,260,620,'#6a3df0'],[1420,430,640,'#1f7bff'],[1000,120,460,'#ff4f8b']].map(([x,y,l,c],i)=>`<radialGradient id="nb${i}"><stop stop-color="${c}" stop-opacity=".55"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient><ellipse cx="${x}" cy="${y}" rx="${l}" ry="${l*.62}" fill="url(#nb${i})"/>`).join('')+Array.from({length:260},()=>`<circle cx="${q()*1920|0}" cy="${q()*720|0}" r="${(q()*q()*2.6+.4).toFixed(1)}" fill="#fff" opacity="${(q()*.8+.2).toFixed(2)}"/>`).join('')+`<circle cx="1640" cy="640" r="260" fill="url(#pl)"/><path d="M1290 700Q1640 560 1990 560" fill="none" stroke="#fff" stroke-width="10" opacity=".22"/>`}
 else if(k=='tunel'){h=rc(0,0,1920,720,d?'#e4e8ee':'#07080c');for(let i=0;i<11;i++){const z=Math.pow(1.42,i)*22,o=.12+i*.05;h+=`<path d="M${960-z*1.5|0} ${330+z*.62|0}V${330-z*.1|0}A${z*1.5|0} ${z*.9|0} 0 0 1 ${960+z*1.5|0} ${330-z*.1|0}V${330+z*.62|0}" fill="none" stroke="${i%2?'var(--a)':d?'#7f8796':'#dfe5f2'}" stroke-width="${(1+i*1.1).toFixed(1)}" opacity="${o.toFixed(2)}"/>`}h+=`<path d="M927 344 -300 720H2220L993 344Z" fill="${d?'#b8bec9':'#101218'}"/><path d="M956 350 900 720H1020L964 350Z" fill="var(--a)" opacity=".5"/>`}
 else if(k=='ondas'){h=rc(0,0,1920,720,d?'#edf0f5':'#0a0b11');for(let i=0;i<9;i++){const y=150+i*62,a=90-i*6;h+=`<path d="M0 ${y}C320 ${y-a} 560 ${y+a} 960 ${y}S1600 ${y-a*1.3|0} 1920 ${y+a*.6|0}V720H0Z" fill="${i%2?'var(--d)':'var(--a)'}" opacity="${d?.10:.13}"/>`}}
 else if(k=='couro')h=rc(0,0,1920,720,`url(#${d?'cod':'con'})`)+[0,1,2,3,4,5,6,7].map(i=>`<path d="M${i*274} 0V720" stroke="#000" stroke-width="7" opacity=".34"/><path d="M${i*274-12} 0V720M${i*274+12} 0V720" stroke="${d?'#fff':'#d9b48f'}" stroke-width="3" stroke-dasharray="17 11" opacity=".5"/>`).join('')+rc(0,0,1920,720,'url(#v)');
 else if(k=='degrade')h=rc(0,0,1920,720,d?'#f3f4f8':'#0b0c12')+['0 0 1100 var(--a)','1920 720 1150 var(--d)','1500 0 760 var(--a)'].map((t,i)=>{const[x,y,l,c]=t.split(' ');return`<radialGradient id="dg${i}"><stop stop-color="${c}" stop-opacity="${i==2?.35:.8}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient><circle cx="${x}" cy="${y}" r="${l}" fill="url(#dg${i})"/>`}).join('');
 else if(k=='chuva'){const q=rnd(23);h=rc(0,0,1920,720,`url(#${d?'chd':'chn'})`)+Array.from({length:34},()=>{const c=['#ffb347','#ff5a4d','#ffe2a8','#6fb6ff'][q()*4|0];return`<circle cx="${q()*1920|0}" cy="${260+q()*330|0}" r="${26+q()*58|0}" fill="${c}" opacity="${(d?.14:.12)+q()*.16}"/>`}).join('')+Array.from({length:150},()=>{const x=q()*1920|0,y=q()*720|0,z=(2+q()*q()*9).toFixed(1);return`<ellipse cx="${x}" cy="${y}" rx="${z}" ry="${(z*1.25).toFixed(1)}" fill="#fff" opacity="${(.14+q()*.22).toFixed(2)}"/>`}).join('')+Array.from({length:16},()=>`<path d="M${q()*1920|0} ${q()*300|0}v${120+q()*240|0}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".10"/>`).join('')}
 else if(k=='circuito')h=rc(0,0,1920,720,d?'#cfd6dd':'#0e1116')+['#000|230|.16',(d?'#4c525c':'#23272f')+'|200|1'].map(t=>{const[c,w,o]=t.split('|');return`<path d="M-80 560C360 700 420 180 860 260S1240 640 1560 470 1700 60 2040 120" fill="none" stroke="${c}" stroke-width="${w}" opacity="${o}"/>`}).join('')+`<path d="M-80 560C360 700 420 180 860 260S1240 640 1560 470 1700 60 2040 120" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="46 40" opacity=".5"/>`+[-106,106].map(o=>`<g transform="translate(0 ${o})"><path d="M-80 560C360 700 420 180 860 260S1240 640 1560 470 1700 60 2040 120" fill="none" stroke="#fff" stroke-width="16" opacity=".75"/><path d="M-80 560C360 700 420 180 860 260S1240 640 1560 470 1700 60 2040 120" fill="none" stroke="var(--a)" stroke-width="16" stroke-dasharray="40 40"/></g>`).join('');
 else if(k=='ponte'){const c=d?'#8a3b32':'#b5493b',y=x=>x<560?200+(x-560)*(x-560)/900:x>1360?200+(x-1360)*(x-1360)/900:200+(.25-Math.pow((x-960)/800,2))*4*250;h=rc(0,0,1920,720,`url(#${d?'ptd':'ptn'})`)+`<path d="M0 520 260 470 520 505 820 480 1200 510 1520 465 1920 500V720H0Z" fill="${d?'#8fa7b8':'#141a33'}"/>`+rc(0,560,1920,160,d?'#6f9ab5':'#0d1430');let p='',v='';for(let x=0;x<=1920;x+=40){const t=Math.min(500,y(x));p+=(x?'L':'M')+x+' '+(t|0);v+=`M${x} ${t|0}V500`}h+=`<path d="${v}" stroke="${c}" stroke-width="3" opacity=".7"/><path d="${p}" fill="none" stroke="${c}" stroke-width="9"/>`+[560,1360].map(x=>rc(x-26,170,14,430,c)+rc(x+12,170,14,430,c)+[190,290,390].map(t=>rc(x-26,t,52,14,c)).join('')).join('')+rc(0,498,1920,16,c)}
 else if(k=='neve'){const q=rnd(61);h=rc(0,0,1920,720,`url(#${d?'ned':'nen'})`)+`<path d="M0 470 260 250 420 370 700 130 960 400 1180 240 1420 420 1660 200 1920 400V720H0Z" fill="${d?'#9fb8cf':'#3b5272'}"/><path d="M700 130 590 226 650 214 700 256 748 212 806 240ZM260 250 178 320 236 308 276 338 344 312ZM1660 200 1560 284 1622 270 1668 306 1712 268 1776 290ZM1180 240 1106 302 1160 292 1196 318 1254 295Z" fill="#fff" opacity="${d?1:.85}"/><path d="M0 560Q420 470 900 560T1920 530V720H0Z" fill="${d?'#f4f8fc':'#8ba3c0'}"/><path d="M0 640Q560 560 1100 630T1920 610V720H0Z" fill="${d?'#fff':'#b4c6da'}"/>`+Array.from({length:130},()=>`<circle cx="${q()*1920|0}" cy="${q()*720|0}" r="${(1.5+q()*4).toFixed(1)}" fill="#fff" opacity="${(.3+q()*.6).toFixed(2)}"/>`).join('')}
 else if(k=='tropical'){const pm=(x,y,z,v)=>`<g transform="translate(${x} ${y}) scale(${v*z} ${z})" fill="${d?'#1f4a3d':'#140d22'}"><path d="M-8 0Q-30-190 30-360L46-354Q-4-190 16 0Z"/>${[-168,-140,-100,-62,-28,2,28,176].map(a=>`<path transform="translate(38 -356) rotate(${a})" d="M0 0Q90-54 196 12Q90-14 0 0Z"/>`).join('')}</g>`;h=rc(0,0,1920,720,`url(#${d?'trd':'trn'})`)+`<circle cx="1180" cy="440" r="96" fill="#ffe6b0"/>`+rc(0,440,1920,280,d?'#2f9fb8':'#2a2458')+Array.from({length:14},(_,i)=>rc(1180-(100-i*4),452+i*13,200-i*8,4,'#ffe6b0','opacity=".45"')).join('')+`<path d="M0 650Q480 570 1000 660T1920 630V720H0Z" fill="${d?'#f0d9a8':'#1b1230'}"/>`+pm(250,690,1.25,1)+pm(420,700,.9,-1)+pm(1700,690,1.15,-1)}
 else if(k=='retro'){h=rc(0,0,1920,720,`url(#${d?'red':'ren'})`)+`<circle cx="960" cy="330" r="230" fill="url(#sl)"/>`+[0,1,2,3,4].map(i=>rc(700,300+i*30,520,5+i*3,d?'#e9a8c6':'#3a1052')).join('')+rc(0,440,1920,280,d?'#c9b6e6':'#12061f');let p='';for(let i=-16;i<=16;i++)p+=`M${960+i*40} 440L${960+i*210} 720`;for(let i=0;i<9;i++)p+=`M0 ${440+i*i*4.4|0}H1920`;h+=`<path d="${p}" stroke="${d?'#8a3fae':'#ff4fc3'}" stroke-width="2.5" opacity=".75"/>`}
 else if(k=='madeira'){const q=rnd(15);h=rc(0,0,1920,720,`url(#${d?'mad':'man'})`);for(let i=0;i<46;i++){const y=q()*740|0,a=q()*26-13;h+=`<path d="M0 ${y}C500 ${y+a|0} 900 ${y-a*1.6|0} 1920 ${y+a*.7|0}" fill="none" stroke="${q()>.5?'#000':'#ffd9a8'}" stroke-width="${(1+q()*5).toFixed(1)}" opacity="${(.05+q()*.13).toFixed(2)}"/>`}h+=[180,360,540].map(y=>rc(0,y,1920,3,'#000','opacity=".3"')).join('')+rc(0,0,1920,720,'url(#v)')}
 else if(k=='preto')h=rc(0,0,1920,720,d?'#fff':'#000');
 else if(k=='carbono')""")
r("+lg('dk','#0000','#000000d9')","+lg('dk','#0000','#000000d9')+lg('chn','#0a101c','#17233a','#0b111d')+lg('chd','#a9b8c8','#c9d5df','#dfe6ec')+lg('ptn','#141a3c','#5a3563','#e07a56')+lg('ptd','#a7cbe6','#dfeaf0','#f6e6d2')+lg('nen','#101b33','#2f4a70','#7c97b8')+lg('ned','#8fbde2','#cfe3f2','#eef5fa')+lg('trn','#2a1a5e','#b8406f','#ff9a5a')+lg('trd','#7fd0ea','#bfe9ee','#fbe6bd')+lg('ren','#1a0838','#5a1a70','#e0407f')+lg('red','#d8c3f0','#f4c6dc','#fbdcc4')+lg('sl','#ffe26a','#ff5a8a')+lg('man','#4a2a16','#3a1f10','#2a150a')+lg('mad','#c99a68','#b98556','#a87447')+lg('aun','#050a1c','#0c2440','#13405a')+lg('aud','#a9c8e8','#d9ecf5','#eef6fa')+lg('dun','#2b1738','#8c3f4c','#e08a55')+lg('dud','#8cc3ea','#f3e3c8','#f7cf9b')+lg('fon','#0d1a24','#24453f','#2f5a4e')+lg('fod','#cfe3e6','#e6f1ee','#f2f7f4')+lg('nv','#fff0',st.day?'#ffffffb0':'#9fc4b833','#fff0')+lg('con','#4a2d1c','#38200f','#241308')+lg('cod','#d9b48c','#c79c70','#b0845a')+`<radialGradient id=\"pl\" cx=\".35\" cy=\".25\" r=\".9\"><stop stop-color=\"#8fb7ff\"/><stop offset=\".5\" stop-color=\"#3558b8\"/><stop offset=\"1\" stop-color=\"#0a1030\"/></radialGradient>`")
# menu dos fundos: seis por fila
r("panel=='s',lo=panel=='l',ce=","panel=='s',fu=panel=='b',lo=panel=='l',ce=")
r('W=three?336:lo','W=three?336:fu?288:lo'); r('H=three?126:lo','H=three?126:fu?98:lo'); r('xx=three?54+i%5*369:lo','xx=three?54+i%5*369:fu?44+i%6*308.8:lo'); r('y=three?142+(i/5|0)*190:lo','y=three?142+(i/5|0)*190:fu?124+(i/6|0)*146:lo'); r('lo?31:three?37:42','lo||fu?31:three?37:42')
# ---- letra
r('st={l:0,b:0,m:0,s:0,c:0,day:false}','st={l:0,b:0,m:0,s:0,c:0,f:0,day:false}')
r("const tx=(t,x,y,z,o='',w=500)=>`<text x=\"${x}\" y=\"${y}\" font-size=\"${z}\"","""// nome, tipo de letra e ajuste de tamanho, para as letras mais largas caberem nos mesmos sítios
const LT=[['De origem','Saira',1],['Redonda','Nunito',.97],['Moderna','Montserrat',.87],['Desportiva','Exo',.96],['Digital','Orbitron',.78],['Estreita','Oswald',1.02],['Elegante','Playfair',.96],['Técnica','JBMono',.82]];let fz=1;
const letra=()=>{fz=LT[st.f][2];document.documentElement.style.setProperty('--fl',LT[st.f][1]+',Saira,Roboto,sans-serif')};
const tx=(t,x,y,z,o='',w=500)=>`<text x="${x}" y="${y}" font-size="${+(z*fz).toFixed(1)}\"""")
r('<g style="font-family:-apple-system,BlinkMacSystemFont,Inter,Saira,Roboto,sans-serif">','<g${st.f?\'\':\' style="font-family:-apple-system,BlinkMacSystemFont,Inter,Saira,Roboto,sans-serif"\'}>')
r("['s',13]","['s',13],['f',8]")
r("function draw(){","function draw(){letra();")
r("['c','Cor'],['y','Definições']],L={b:B,m:M,l:LG,s:S,c:C}[panel];","['c','Cor'],['f','Letra'],['y','Definições']],L={b:B,m:M,l:LG,s:S,c:C,f:LT}[panel];")
r(" L.forEach((x,i)=>{const three=panel=='s'",""" if(panel=='f')return h+LT.map((x,i)=>{const X0=44+i%4*464,y=140+(i>>2)*270,on=st.f==i;return btn('o'+i,x[0],`<rect class="f" x="${X0}" y="${y}" width="440" height="238" rx="26" fill="url(#g)" stroke="${on?'var(--a)':'var(--l)'}" stroke-width="${on?10:2}"/><g style="font-family:${x[1]},Saira"><text x="${X0+220}" y="${y+112}" font-size="${96*x[2]}" font-weight="600" ${mid}>12:48</text><text x="${X0+220}" y="${y+158}" font-size="${30*x[2]}" font-weight="500" ${mid}>Navegação</text></g>`+`<text x="${X0+220}" y="${y+210}" font-size="28" font-weight="${on?700:500}" style="font-family:Saira" ${mid}>${x[0]+(on?', em uso':'')}</text>`)}).join('');
 L.forEach((x,i)=>{const three=panel=='s'""")
r("font:16px/1.5 Saira,","font:16px/1.5 var(--fl,Saira),")
r("<style>\n@font-face","<style>\n@font-face{font-family:Nunito;src:url(nunito.woff2) format('woff2');font-weight:100 900}@font-face{font-family:Montserrat;src:url(montserrat.woff2) format('woff2');font-weight:100 900}@font-face{font-family:Exo;src:url(exo.woff2) format('woff2');font-weight:100 900}@font-face{font-family:Orbitron;src:url(orbitron.woff2) format('woff2');font-weight:100 900}@font-face{font-family:Oswald;src:url(oswald.woff2) format('woff2');font-weight:100 900}@font-face{font-family:Playfair;src:url(playfair.woff2) format('woff2');font-weight:100 900}@font-face{font-family:JBMono;src:url(mono.woff2) format('woff2');font-weight:100 900}\n@font-face")
# ---- símbolos em cima, iguais em todos os estilos: avisos, GPS, Bluetooth, Wi-Fi e rede. Os desligados ficam apagados
r("const LT=","""const op=(v,i)=>v>=i?1:.28,sg=(x,y,z,b)=>`<g transform="translate(${x-z/2} ${y-z/2}) scale(${z/24})" fill="none" stroke="var(--t)" stroke-width="2.6" stroke-linecap="round">${b}</g>`;
const leque=(x,y,z,v)=>sg(x,y,z,`<circle cx="12" cy="19" r="1.2" fill="var(--t)" stroke-width="1.4" opacity="${op(v,0)}"/>`+['M8.600 15.400a4.800 4.800 0 0 1 6.800 0','M5.400 11.900a9.300 9.300 0 0 1 13.200 0','M2.200 8.400a13.800 13.800 0 0 1 19.600 0'].map((d,i)=>`<path d="${d}" opacity="${op(v,i+2)}"/>`).join(''));
const barras=(x,y,z,v)=>sg(x,y,z,[3,7,11,16].map((l,i)=>`<path d="M${4+i*5.3} 20v-${l}" opacity="${op(v,i+1)}"/>`).join(''));
const rede=(x,y,o='class="sh"',q=1)=>`<g transform="translate(${x} ${y}) scale(${q})">${ic('bell',0,-10,38,'t')+tx(SY.listener?SY.notif:'--',26,0,30,o)+ic('sat',104,-10,38,'t')+tx(SY.fix?SY.sats:'--',132,0,30,o)}<g opacity="${SY.bt?1:.28}">${ic('bt',232,-10,38,'t')}</g>${leque(300,-13,42,SY.wifi===undefined?-1:SY.wifi)+tx(SY.tipo||'',428,0,30,'text-anchor="end" '+o,600)+barras(462,-13,42,SY.movel===undefined?-1:SY.movel)}</g>`;
const ceu=(x,y,z,o='class="sh"')=>wok()?ic(wx(WX.current.weather_code)[0],x,y-z*.36,z*1.35,'c')+tx(deg(WX.current.temperature_2m),x+z*.95,y,z,o,600):'';
const pq=(x,y,o='class="sh"')=>`<rect x="${x}" y="${y-30}" width="40" height="40" rx="12" fill="#0a63e6"/>`+tx('P',x+20,y,29,mw,700)+tx(park(),x+52,y,29,o);
const LT=""")
def corta(a,b,n):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index(b,i); s=s[:i]+n+s[j:]
corta("(SY.listener?ic('bell',1380,70,38,'t')",";\n","rede(1380,80)")
corta("`<g transform=\"translate(${dx} 0)\">`+(SY.listener",";\n","rede(1380+dx,y)")
corta("pill(40,460)+ic('sig'",";\n","pill(40,520)+rede(74,85,'')+pill(1474,406)+(wok()?ceu(1524,85,30,'')+tx(cutt(wx(WX.current.weather_code)[1],16),1622,85,28,'class=\"m\"'):tx('Sem meteorologia',1510,85,28,'class=\"m\"'))")
# o que faltava em cada estilo: tempo e P
r("+d(l[0],330)+","+pq(680,82)+ceu(1220,82,34)+d(l[0],330)+")
r("estados(74,-665)+","estados(74,-665)+ceu(1196,186,40)+")
r("estados(488,-1306)+","estados(488,-1306)+ceu(1010,390,60)+")
r("+tx(dia,64,80,30,sh)+estados(80);","+tx(dia,64,80,30,sh)+estados(80)+ceu(1220,80,32);")
# ---- cor dos botões
r("+K.map(","+(IC[st.i][1]||K).map(")
r("const LT=","const IC=[['Várias cores'],['Cor do tema',Array(6).fill(['var(--a)','var(--d)'])],['Discretos',Array(6).fill(['#4b505c','#292c35'])]];\nconst LT=")
r("c:0,f:0,day","c:0,f:0,i:0,day"); r("['f',8]","['f',8],['i',3]")
r("ce?350:440,H=","ce?350:440,co=panel=='c',H="); r("lo?98:212,xx","lo?98:co?150:212,xx"); r(":134+(i/(ce?5:4)|0)*284",":co?130+(i/4|0)*212:134+(i/(ce?5:4)|0)*284")
r(" return h}\nconst DG"," if(panel=='c')h+=tx('Botões das apps',44,612,30,'',600)+IC.map((x,i)=>btn('i'+i,x[0],`<rect class=\"f\" x=\"${330+i*520}\" y=\"562\" width=\"500\" height=\"84\" rx=\"26\" fill=\"url(#g)\" stroke=\"${st.i==i?'var(--a)':'var(--l)'}\" stroke-width=\"${st.i==i?8:2}\"/>`+(x[1]||K).slice(0,3).map((c,j)=>`<linearGradient id=\"b${i}${j}\" x2=\"0\" y2=\"1\"><stop stop-color=\"${c[0]}\"/><stop offset=\"1\" stop-color=\"${c[1]}\"/></linearGradient><rect x=\"${352+i*520+j*56}\" y=\"580\" width=\"48\" height=\"48\" rx=\"14\" fill=\"url(#b${i}${j})\"/>`).join('')+tx(x[0],536+i*520,614,29,'',600))).join('');\n return h}\nconst DG") if " return h}\nconst DG" in s else r(" return h}\n// versão nova"," if(panel=='c')h+=tx('Botões das apps',44,612,30,'',600)+IC.map((x,i)=>btn('i'+i,x[0],`<rect class=\"f\" x=\"${330+i*520}\" y=\"562\" width=\"500\" height=\"84\" rx=\"26\" fill=\"url(#g)\" stroke=\"${st.i==i?'var(--a)':'var(--l)'}\" stroke-width=\"${st.i==i?8:2}\"/>`+(x[1]||K).slice(0,3).map((c,j)=>`<linearGradient id=\"b${i}${j}\" x2=\"0\" y2=\"1\"><stop stop-color=\"${c[0]}\"/><stop offset=\"1\" stop-color=\"${c[1]}\"/></linearGradient><rect x=\"${352+i*520+j*56}\" y=\"580\" width=\"48\" height=\"48\" rx=\"14\" fill=\"url(#b${i}${j})\"/>`).join('')+tx(x[0],536+i*520,614,29,'',600))).join('');\n return h}\n// versão nova")
r(" else if(k=='pg+')"," else if(k[0]=='i'){st.i=+k[1];save()}\n else if(k=='pg+')")
# conta e iPhone
COMUM="""const NOMES={fundo:['b',B,0],centro:['m',M,0],marca:['l',LG,0],estilo:['s',S,0],cor:['c',C,2],letra:['f',LT,0],botoes:['i',IC,0]};let fotoV=get('fotoV',foto?1:0),logoV=get('logoV',logo?1:0);
const valores=()=>{const r={dia:st.day,foto:fotoV,logo:logoV,atalhos:slots&&JSON.parse(JSON.stringify(slots))};for(const k in NOMES){const[a,l,i]=NOMES[k];r[k]=l[st[a]][i]}return r};
const aplicar=n=>{for(const k in n){const v=n[k];if(NOMES[k]){const[a,l,i]=NOMES[k],j=l.findIndex(x=>x[i]===v);if(j>=0)st[a]=j}else if(k=='dia')st.day=!!v;else if(k=='atalhos'&&Array.isArray(v)&&v.length==7&&v.every((g,i)=>i==5||Array.isArray(g)&&g.length==4&&g.every(c=>typeof c=='string'))){slots=JSON.parse(JSON.stringify(v));put('slots',slots)}}save();draw()};
const porImagem=(k,v,d)=>{if(typeof d!='string'||!/^data:image\\/(png|jpeg);base64,[A-Za-z0-9+\\/=]+$/.test(d)||!put(k,d))return false;put(k+'V',v);if(k=='foto'){foto=d;fotoV=v}else{logo=d;logoV=v}bgk='';draw();return true};
"""
r("const save=()=>{try{localStorage.launcher2=JSON.stringify(st)}catch{}};","const save=()=>{try{localStorage.launcher2=JSON.stringify(st)}catch(e){}Sinc.avisar()};")
r("let bgk='';\n","let bgk='';\n"+COMUM)
r("put('slots',slots);const g=pick[0]","put('slots',slots);Sinc.avisar();const g=pick[0]")
cut("const q=Math.min(1,(a=='foto'","im.onerror","""URL.revokeObjectURL(u);const v=Date.now(),d=reduzir(im,a=='foto'?1920:512,a=='foto');if(porImagem(a,v,d)){if(a=='foto')st.b=7;else{st.l=23;st.m=8}save()}else say('Imagem demasiado grande para guardar');draw()};
 """)
r("const closeAll=()=>{panel=''","const closeAll=()=>{$('cx').hidden=true;panel=''")
r(" else if(k=='pg+')"," else if(k=='conta')conta();\n else if(k=='pg+')")
r('<input id="ph"','<div id="cx" hidden></div><input id="ph"')
r(".mute{pointer-events:none}","""#cx{position:fixed;top:0;left:0;right:0;bottom:0;z-index:2;background:#0b0c10;overflow:auto;padding:3vh 0;font-size:24px;line-height:1.35}#cx[hidden]{display:none}#cx form{width:800px;max-width:92%;margin:auto}#cx h2{font-size:34px;margin:0 0 6px}#cx p{margin:0 0 16px;color:#c3c2ca;max-width:none}
#cx input{display:block;width:100%;height:64px;margin:0 0 12px;padding:0 20px;font:inherit;color:#fff;background:#1d1f27;border:1px solid #55525a;border-radius:16px}#cx button{height:64px;border-radius:32px;padding:0 34px;margin:0 12px 0 0}#cx .ok{background:#c91b26;border-color:#c91b26}#cx button:disabled{opacity:.5}
.mute{pointer-events:none}""")
r("loadApps();if(!slots)auto();","""// ---- conta
function conta(m){const c=$('cx'),q=Sinc.quem(),h=Sinc.ler('quando',0);c.hidden=false;
 c.innerHTML=q?`<form><h2>Ligado como ${esc(q)}</h2><p>O que escolheres no OnHorizon do iPhone aparece aqui, e o que mudares aqui aparece lá. A lista de apps deste rádio também vai para a tua conta, para escolheres os atalhos no iPhone.</p><p id="conta-ca">${esc(m||(Sinc.estado()?Sinc.explicar(Sinc.estado()):h?'Atualizado às '+new Date(h).toLocaleTimeString('pt-PT',{hour:'2-digit',minute:'2-digit'}):'A atualizar'))}</p><button type="button" class="ok" id="conta-c1">Atualizar agora</button><button type="button" id="conta-c2">Terminar sessão</button><button type="button" id="conta-c0">Fechar</button></form>`
 :`<form><h2>Ligar ao iPhone</h2><p>Entra com a mesma conta do Norteo e do Alô.</p><input id="conta-cn" placeholder="Nome ou e-mail" aria-label="Nome ou e-mail" autocomplete="username" autocapitalize="off" autocorrect="off" spellcheck="false" required><input id="conta-cp" type="password" placeholder="Palavra-passe" aria-label="Palavra-passe" autocomplete="current-password" required><p id="conta-ca" role="status">${esc(m||'A lista de apps deste rádio também vai para a tua conta, para escolheres os atalhos no iPhone.')}</p><button class="ok" id="conta-c3">Entrar</button><button type="button" id="conta-c0">Fechar</button></form>`;
 $('conta-c0').onclick=()=>{c.hidden=true;draw()};
 if(q){$('conta-c1').onclick=()=>{$('conta-ca').textContent='A atualizar';Sinc.correr()};$('conta-c2').onclick=()=>{Sinc.sair();conta('Sessão terminada. As definições ficam neste rádio.')}}
 else c.firstChild.onsubmit=e=>{e.preventDefault();$('conta-c3').disabled=true;$('conta-ca').textContent='A entrar';Sinc.entrar($('conta-cn').value,$('conta-cp').value).then(()=>{conta();Sinc.correr()},x=>{$('conta-c3').disabled=false;$('conta-ca').textContent=Sinc.explicar(x.message)})}}
const icone=c=>new Promise(ok=>{const i=new Image();i.onload=()=>{const k=document.createElement('canvas');k.width=k.height=72;k.getContext('2d').drawImage(i,0,0,72,72);ok(k.toDataURL('image/png'))};i.onerror=()=>ok('');i.src='icon/'+encodeURI(c)});
Sinc.ligar({carro:true,valores,aplicar,porImagem,imagem:k=>k=='foto'?foto:logo,
 depois:async d=>{const o={},l=JSON.stringify(apps);
  if(l!==Sinc.ler('apps','')){const ic={};let n=0;for(const a of apps){const x=await icone(a[1]);n+=x.length+a[1].length;if(n>700000)break;ic[a[1]]=x}o.apps=apps;o.icones=ic}
  if(d.mudado&&d.mudado!==Sinc.ler('recebido',0))o.recebido=d.mudado;
  if(VER&&VER!==Sinc.ler('versao',''))o.versao=VER;
  if(Object.keys(o).length){await Sinc.gravar('ondash-carro',o);if(o.apps)Sinc.guardar('apps',l);if(o.recebido)Sinc.guardar('recebido',o.recebido);if(o.versao)Sinc.guardar('versao',o.versao)}},
 mudou:()=>{if(!$('cx').hidden&&Sinc.quem())conta()}});
setInterval(()=>{if(!document.hidden){loadApps();Sinc.correr()}},6e4);setTimeout(Sinc.correr,3000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)setTimeout(Sinc.correr,1500)});
$('nova-s').onclick=()=>{if(Rumo.atualizar)Rumo.atualizar()};$('nova-n').onclick=()=>{calada=VNOVA;balao()};
setInterval(()=>{if(!document.hidden&&Rumo.procurar)Rumo.procurar()},6e5);if(Rumo.procurar)setTimeout(()=>Rumo.procurar(),4000);
loadApps();if(!slots)auto();""")
# ---- 1.5: roda dentada, dia e noite automático, a tua cor, aviso de velocidade, arranque, apps escondidas, apagar o ecrã
r("const LT=[","""// dia ou noite pela altura do sol; sem posição conhecida, conta a partir de Lisboa
const sol=()=>{const d=new Date(),la=(WX&&WX.latitude||38.7)*Math.PI/180,lo=WX&&WX.longitude||-9.1,n=(Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate())-Date.UTC(d.getUTCFullYear(),0,0))/864e5,g=2*Math.PI/365*(n-81),de=.4093*Math.sin(g),eq=9.87*Math.sin(2*g)-7.53*Math.cos(g)-1.5*Math.sin(g),ha=(d.getUTCHours()*60+d.getUTCMinutes()+eq+4*lo-720)/4*Math.PI/180;return Math.sin(la)*Math.sin(de)+Math.cos(la)*Math.cos(de)*Math.cos(ha)>-.0145};
// st.n é o que foi escolhido à mão; st.day é o que se vê
const setDia=v=>{st.a=false;st.n=st.day=v},setAuto=()=>{st.a=true;st.day=sol()};
// a tua cor: 24 tons, sempre escuros o bastante para o texto branco se ler por cima
const TONS=Array.from({length:24},(_,i)=>{const f=l=>{const a=.78*Math.min(l,1-l),c=n=>{const k=(n+i/2)%12;return l-a*Math.max(-1,Math.min(k-3,9-k,1))};return[c(0),c(8),c(4)]},lin=x=>x<=.04045?x/12.92:Math.pow((x+.055)/1.055,2.4),hx=l=>'#'+f(l).map(x=>Math.round(x*255).toString(16).padStart(2,'0')).join('');let l=.56;while(l>.2){const[a,b,c]=f(l).map(lin);if(.2126*a+.7152*b+.0722*c<.2)break;l-=.01}return[hx(l),hx(l*.42)]});
const tomar=h=>{st.h=h;C[9][0]=TONS[h][0];C[9][1]=TONS[h][1]};let ponto=false;
// a roda dentada dupla das nossas apps, com as cores do logótipo: igual em todos os estilos e temas
const RODA='<path d="M12.00 16.60L12.00 20.40M8.02 9.70L4.73 7.80M15.98 9.70L19.27 7.80" stroke="#ff3547" stroke-width="1.7" fill="none"/><path d="M11.00 1.75L11.23 0.33L12.77 0.33L13.00 1.75L14.22 1.94L14.87 0.66L16.34 1.14L16.12 2.56L17.22 3.12L18.24 2.10L19.49 3.01L18.84 4.30L19.70 5.16L20.99 4.51L21.90 5.76L20.88 6.78L21.44 7.88L22.86 7.66L23.34 9.13L22.06 9.78L22.25 11.00L23.67 11.23L23.67 12.77L22.25 13.00L22.06 14.22L23.34 14.87L22.86 16.34L21.44 16.12L20.88 17.22L21.90 18.24L20.99 19.49L19.70 18.84L18.84 19.70L19.49 20.99L18.24 21.90L17.22 20.88L16.12 21.44L16.34 22.86L14.87 23.34L14.22 22.06L13.00 22.25L12.77 23.67L11.23 23.67L11.00 22.25L9.78 22.06L9.13 23.34L7.66 22.86L7.88 21.44L6.78 20.88L5.76 21.90L4.51 20.99L5.16 19.70L4.30 18.84L3.01 19.49L2.10 18.24L3.12 17.22L2.56 16.12L1.14 16.34L0.66 14.87L1.94 14.22L1.75 13.00L0.33 12.77L0.33 11.23L1.75 11.00L1.94 9.78L0.66 9.13L1.14 7.66L2.56 7.88L3.12 6.78L2.10 5.76L3.01 4.51L4.30 5.16L5.16 4.30L4.51 3.01L5.76 2.10L6.78 3.12L7.88 2.56L7.66 1.14L9.13 0.66L9.78 1.94ZM4 12a8 8 0 1 0 16 0a8 8 0 1 0 -16 0Z" fill="#ff3547" fill-rule="evenodd"/><path d="M11.21 7.16L11.35 6.14L12.65 6.14L12.79 7.16L13.73 7.42L14.37 6.60L15.49 7.25L15.10 8.21L15.79 8.90L16.75 8.51L17.40 9.63L16.58 10.27L16.84 11.21L17.86 11.35L17.86 12.65L16.84 12.79L16.58 13.73L17.40 14.37L16.75 15.49L15.79 15.10L15.10 15.79L15.49 16.75L14.37 17.40L13.73 16.58L12.79 16.84L12.65 17.86L11.35 17.86L11.21 16.84L10.27 16.58L9.63 17.40L8.51 16.75L8.90 15.79L8.21 15.10L7.25 15.49L6.60 14.37L7.42 13.73L7.16 12.79L6.14 12.65L6.14 11.35L7.16 11.21L7.42 10.27L6.60 9.63L7.25 8.51L8.21 8.90L8.90 8.21L8.51 7.25L9.63 6.60L10.27 7.42ZM8.7 12a3.3 3.3 0 1 0 6.6 0a3.3 3.3 0 1 0 -6.6 0Z" fill="#fff" fill-rule="evenodd"/><circle cx="12" cy="12" r="2.1" fill="#ff3547"/>';
const roda=(x,y,z)=>btn('p:y','Definições',`<circle class="f" cx="${x+z/2}" cy="${y+z/2}" r="${z/2}" fill="#0b0c0f" stroke="#ffffff2e" stroke-width="1.5"/><g transform="translate(${x+z*.14} ${y+z*.14}) scale(${z*.03})">${RODA}</g>`+(ponto?`<circle cx="${x+z*.86}" cy="${y+z*.14}" r="11" fill="#ff3b30" stroke="#fff" stroke-width="3"/>`:''));
tomar(st.h);st.day=st.a?sol():st.n;
let lim=get('lim',0),arr=get('arr',''),esc0=get('esc',[]),dest=get('dest',null),aoMudar=()=>{};const LIMS=[0,50,80,90,100,120,130];
const LT=[""")
r(",'Verde']]",",'Verde'],['#7a3df0','#35127a','Roxo'],['#7a3df0','#35127a','A tua cor']]"); r("['c',8]]","['c',10],['h',24]]")
r("f:0,i:0,day:false}","f:0,i:2,h:18,a:false,n:false,day:false}")
r("st.day=!!o.day}catch","st.n=!!(o.n===undefined?o.day:o.n);st.a=!!o.a}catch")
# o botão passa a Temas e ganha a roda ao lado
r("pers=(x,y,w,z)=>pil('p:b','Personalizar','set',x,y,w,z)","pers=(x,y,w,z)=>pil('p:b','Temas','set',x,y,w-z-10,z)+roda(x+w-z,y,z)")
r("R(1592,616,288,72,36,'class=\"f\" fill=\"transparent\"')+ic('set',1634,652,38,'t')+tx('Personalizar',1664,663,30,'',600))","R(1592,616,196,72,36,'class=\"f\" fill=\"transparent\"')+ic('set',1634,652,38,'t')+tx('Temas',1664,663,30,'',600))}${roda(1800,616,72)")
r("B1('p:b','Personalizar',1517,480,363,94,ic('set',1570,527,42,'t')+tx('Personalizar',1608,538,31,'',600))","B1('p:b','Temas',1517,480,257,94,ic('set',1570,527,42,'t')+tx('Temas',1608,538,31,'',600))+roda(1786,480,94)")
r("btn('p:b','Personalizar',`<rect class=\"f\" x=\"1600\" y=\"612\" width=\"280\"","btn('p:b','Temas',`<rect class=\"f\" x=\"1600\" y=\"612\" width=\"202\"")
r("${tx('Personalizar',1672,657,30,'class=\"w\"',600)}`)","${tx('Temas',1672,657,30,'class=\"w\"',600)}`)+roda(1812,612,68)")
# menu das cores: cinco por fila, e os tons quando se escolhe A tua cor
r("ce?350:440,co=panel=='c',H=","ce||panel=='c'?350:440,co=panel=='c',H="); r(":ce?44+i%5*370.5",":ce||co?44+i%5*370.5"); r("co?130+(i/4|0)*212","co?130+(i/5|0)*212")
r(" if(panel=='c')h+="," if(panel=='c'&&st.c==9)h+=TONS.map((t,i)=>btn('z:h'+i,'Tom '+(i+1),`<rect class=\"f\" x=\"${44+i*76.4}\" y=\"658\" width=\"70\" height=\"54\" rx=\"14\" fill=\"${t[0]}\" stroke=\"${st.h==i?'var(--t)':'#0000'}\" stroke-width=\"6\"/>`)).join('');\n if(panel=='c')h+=")
r("const bk=st.b+''+st.day+st.c+foto.length","const bk=st.b+''+st.day+C[st.c][0]+foto.length")
# conta: o automático e o tom também vão para o outro lado
r("const r={dia:st.day,","const r={dia:st.n,auto:st.a,tom:st.h,")
r("else if(k=='dia')st.day=!!v;","else if(k=='dia')st.n=!!v;else if(k=='auto')st.a=!!v;else if(k=='tom'&&TONS[v])tomar(v);")
r("put('slots',slots)}}save();draw()};","put('slots',slots)}}st.day=st.a?sol():st.n;save();draw()};")
# ---- definições em três partes
i=s.index("return li('atualizar'"); j=s.index("function drawer()"); s=s[:i]+"""const falta=['home','listener','overlay','gps'].filter(k=>!SY[k]).length,v=lim?lim+' km/h':'Desligado';
 const partes=[['Geral'],['Autorizações'+(falta?': falta'+(falta>1?'m ':' ')+falta:'')],['Rádio']].map(([n],i)=>btn('z:p'+i,n,`<rect class="f" x="${x0+i*420}" y="122" width="404" height="66" rx="33" fill="${sec1==i?'var(--t)':'transparent'}" stroke="var(--l)" stroke-width="2"/><text x="${x0+202+i*420}" y="165" font-size="29" font-weight="600" ${mid}${sec1==i?' style="fill:var(--in)"':''}>${n}</text>`)).join('');
 return partes+(sec1==0?li('atualizar','OnHorizon '+VER,VMSG||(VNOVA?'Há uma versão nova: '+VNOVA:'Procurar uma versão nova'),'Atualizar',0,!VNOVA)+li('conta','Conta e iPhone',q?'Ligado como '+q:'A mesma conta do Norteo e do Alô',q?'Abrir':'Entrar',1,!!q)
  +li('z:auto','Dia e noite','Mudar sozinho quando o sol nasce e se põe',st.a?'Automático':'Manual',2,!st.a)+li('z:arr','Ao ligar o carro, abrir',lab(arr)||'Nenhuma app',lab(arr)?'Mudar':'Escolher',3,1)
  +li('z:lim','Aviso de velocidade',lim?'Apita e acende a margem acima de '+lim+' km/h':'Toca para escolher o limite',v,4,!lim)+li('z:esc','Apps escondidas',esc0.length?esc0.length+(esc0.length>1?' escondidas':' escondida'):'Em Apps, carrega 1 segundo numa app','Ver',5,1)
  +li('z:off','Apagar o ecrã','Fica só a hora; toca para voltar','Apagar',6,1)+li('trip','Viagem',trip.d.toFixed(1).replace('.',',')+' km, máxima '+Math.round(trip.max)+' km/h','Repor',7,1)
 :sec1==1?[['home','Ecrã principal','Abrir ao ligar o rádio e no botão Home'],['listener','Música e notificações','Mostrar e controlar a música'],['overlay','Volume sobre outras apps','Também quando estás no Waze'],['gps','Localização','Velocidade, bússola, viagem e tempo']].map(([k,t,d],i)=>li('s:'+k,t,d,SY[k]?'Ativo':'Ativar',i,SY[k])).join('')
 :[['s:wifi','Wi-Fi','Ligar a uma rede ou ao iPhone'],['s:bluetooth','Bluetooth','Emparelhar o telemóvel'],['s:sound','Som','Volumes do rádio'],['s:display','Ecrã','Brilho e tempo até apagar'],['s:date','Data e hora','Acertar o relógio'],['s:apps','Apps do rádio','Parar, desinstalar ou limpar'],['s:settings','Todas as definições','O menu completo do rádio'],['d1','Diagnóstico','Volumes e sinais, para fotografar']].map(([k,t,d],i)=>li(k,t,d,'Abrir',i,1)).join(''))}
"""+s[j:]
r("y=140+(i>>1)*124;return btn(k,t+', '+b","y=206+(i>>1)*124;return btn(k,t+', '+b"); r("let diagOn=false;","let diagOn=false,sec1=0,verEsc=false;\nconst visiveis=()=>apps.filter(a=>!esc0.includes(a[1])),lista=()=>pick?[['Deixar vazio','']].concat(apps):verEsc?apps.filter(a=>esc0.includes(a[1])):visiveis();")
r("L=pick?[['Deixar vazio','']].concat(apps):apps,n=","L=lista(),n=")
r("tx(pick?'Escolher app para '+(pick[0]==6?'Favoritos':N[pick[0]]):'Apps',60,82,42,'',600)","tx(pick?'Escolher app para '+(pick[0]==9?'abrir ao ligar o carro':pick[0]==6?'Favoritos':N[pick[0]]):verEsc?'Apps escondidas':'Apps',60,82,42,'',600)+(pick?'':verEsc?tx(L.length?'Toca numa para voltar a aparecer':'Não há apps escondidas',60,L.length?120:200,26,'class=\"m\"'):tx('Carrega 1 segundo numa app para a esconder ou desinstalar',170,80,26,'class=\"m\"'))")
r("i==5?apps.length+' instaladas'","i==5?visiveis().length+' instaladas'")
# ---- ecrã apagado
r("(panel=='apps'?drawer():panel?sheet()","(panel=='apps'?drawer():panel=='off'?btn('close','Voltar',rc(-2000,-1500,6000,4000,'#000'))+tx(new Date().toLocaleTimeString('pt-PT',{hour:'2-digit',minute:'2-digit'}),X,390,90,mid+' style=\"fill:#6b6b70;pointer-events:none\"',500):panel?sheet()")
r("function draw(){letra();","let escuro=false;\nfunction draw(){letra();ponto=!!VNOVA;if(escuro!=(panel=='off')){escuro=!escuro;if(Rumo.apagar)Rumo.apagar(escuro)}")
r("pick=null;diagOn=false;","pick=null;verEsc=false;diagOn=false;")
r("panel=k.slice(2);open=-1;diagOn=false}","panel=k.slice(2);open=-1;diagOn=false;verEsc=false;sec1=0;if(panel=='y')loadApps()}\n else if(k.startsWith('z:'))extra5(k.slice(2));")
r("c=slots[g][i];if(hold","c=slots[g][i];if(hold") 
r("const i=+k.slice(1);if(pick){","const i=+k.slice(1),A=lista()[i];if(!A);else if(pick&&pick[0]==9){arr=A[1];put('arr',arr);closeAll();panel='y'}else if(!pick&&hold)ficha(A);else if(verEsc){esc0=esc0.filter(c=>c!=A[1]);put('esc',esc0)}else if(pick){")
r("const c=apps[i][1];closeAll();Rumo.launch(c)","closeAll();Rumo.launch(A[1])")
r("k=='f5'){loadApps();","k=='f5'){loadApps();verEsc=false;")
r("else if(k=='day'){st.day=!st.day;save()}","else if(k=='day'){const a=st.a;setDia(!st.day);save();if(a)say('Dia e noite passou a manual')}")
r("if(dn.k[0]=='x')ht=","if(dn.k[0]=='x'||panel=='apps'&&!pick&&!verEsc&&/^a\\d/.test(dn.k))ht=")
r("// chamadas pela parte Android","""function extra5(k){tocado=true;
 if(k[0]=='h'){tomar(+k.slice(1));save()}else if(k[0]=='p')sec1=+k[1];
 else if(k=='auto'){if(st.a)setDia(st.day);else setAuto();save()}
 else if(k=='lim'){lim=LIMS[(LIMS.indexOf(lim)+1)%LIMS.length];put('lim',lim);if(Rumo.limite)Rumo.limite(lim);margem()}
 else if(k=='arr')choose(9,0);else if(k=='off')panel='off';
 else if(k=='esc'){loadApps();panel='apps';page=0;verEsc=true}}
// carregar 1 segundo numa app
function ficha(a){const c=$('cx');c.hidden=false;c.innerHTML=`<form><h2>${esc(a[0])}</h2><p>Escondida, deixa de aparecer em Apps. Podes voltar a mostrá-la nas Definições.</p><button type="button" class="ok" id="fi-1">Esconder</button><button type="button" id="fi-2">Desinstalar ou parar</button><button type="button" id="fi-0">Fechar</button></form>`;
 const f=()=>{c.hidden=true;draw()};$('fi-0').onclick=f;$('fi-1').onclick=()=>{esc0.push(a[1]);put('esc',esc0);f()};$('fi-2').onclick=()=>{f();Rumo.sys('app:'+a[1])}}
// aviso de velocidade: 3 km/h de folga para não estar sempre a ligar e desligar. O som vem da parte Android, também com outra app à frente.
let acima=false;function margem(){acima=!!lim&&spd!==null&&spd>(acima?lim:lim+3);$('lim').hidden=!acima}
// chamadas pela parte Android""")
r("head=h;if(ch)mini()}","head=h;margem();if(ch)mini()}"); r("gpsAt>8000)spd=null;","gpsAt>8000){spd=null;margem()}")
r('<div id="cx" hidden></div>','<div id="cx" hidden></div><div id="lim" hidden></div>')
r("#cx{position:fixed","#lim{position:fixed;top:0;left:0;right:0;bottom:0;z-index:3;pointer-events:none;box-shadow:inset 0 0 0 .7vw #ff2d2d,inset 0 0 5vw #ff2d2d}#lim[hidden]{display:none}#cx{position:fixed")
r("addEventListener('pointerdown',e=>{","let tocado=false;addEventListener('pointerdown',e=>{tocado=true;")
r("loadApps();if(!slots)auto();","setInterval(()=>{if(st.a&&sol()!=st.day){st.day=!st.day;draw()}},3e4);\nif(Rumo.limite)Rumo.limite(lim);\n// ao ligar o carro abre a app escolhida, se ninguém tocou entretanto no ecrã\nif(Rumo.arranque&&Rumo.arranque()&&arr)setTimeout(()=>{if(!tocado&&lab(arr)){say('A abrir '+lab(arr));draw();Rumo.launch(arr)}},8000);\nloadApps();if(!slots)auto();")
# ---- Relógio e Norteo: nada tapa a hora. Os atalhos abrem na própria fila e o volume no cartão da música
i=s.index("else if(sk=='norteo')"); j=s.index("else if(sk=='mosaico')",i); n=s[i:j]
def rn(a,b):
    global n
    assert n.count(a)==1,(n.count(a),a); n=n.replace(a,b)
rn("const cheio=op>=0||volOn&&!mute;","const som=volOn&&!mute,ab=op>=0&&!mute;")
rn("h+=(cheio?mostra(376,268,1.12,disco+c):estados(","h+=(estados(")
rn("+capa(58,362,110)+","+(som?ic(vol?'vol':'mudo',112,417,76,'t')+tx('Volume',188,400,30,'',600)+tx(vol,684,404,44,'text-anchor=\"end\"',600)+R(188,432,496,14,7,'fill=\"var(--l)\"')+R(188,432,496*Math.min(1,vol/vmax),14,7,'fill=\"var(--a)\"'):capa(58,362,110)+")
rn("+cmd(584,417,84,34))","+cmd(584,417,84,34)))")
rn("+F.map((f,i)=>{","+(ab?[F[op]].concat(slots[op],0).map((f,i)=>{const x=90+i*114.4,q=(k,t,b,o)=>btn(k,t,R(x-46,512,92,92,25,'class=\"f\" '+o)+b);return i==0?q('f'+op,'Fechar '+f[1],ic(f[0],x,558,52,'so2'),`fill=\"url(#k${op})\" stroke=\"#fff\" stroke-width=\"6\"`):i==5?q('close','Fechar atalhos',`<path class=\"i t\" style=\"stroke-width:5\" d=\"M${x-15} 543l30 30M${x+15} 543l-30 30\"/>`,'fill=\"url(#g)\" stroke=\"var(--l)\" stroke-width=\"2\"'):lab(f)?q('x'+(i-1),esc(lab(f)),`<image href=\"icon/${encodeURI(f)}\" x=\"${x-46}\" y=\"512\" width=\"92\" height=\"92\"/>`,'fill=\"transparent\"'):q('x'+(i-1),'Escolher app',`<path class=\"i t\" style=\"stroke-width:5\" d=\"M${x-18} 558h36M${x} 540v36\"/>`,'fill=\"var(--l)\"')}):F.map((f,i)=>{")
rn(")}).join('')\n   +voz(40","}))JOIN\n   +voz(40") if False else None
k=n.index("}).join('')\n   +voz("); n=n[:k]+"})).join('')\n   +voz("+n[k+len("}).join('')\n   +voz("):]
s=s[:i]+n+s[j:]
for a,b in (('226,80,30,','236,80,30,'),('862,82,30,','872,82,30,')): assert a in s,a; s=s.replace(a,b)
# ---- 1.6: o iPhone também muda o aviso de velocidade, a app de arranque e as escondidas, e manda destinos
r("const r={dia:st.n,","const r={limite:lim,arranque:arr,escondidas:esc0,destino:dest,dia:st.n,")
r("else if(k=='tom'&&TONS[v])tomar(v);","else if(k=='tom'&&TONS[v])tomar(v);else if(k=='limite'&&LIMS.includes(v)){lim=v;put('lim',v)}else if(k=='arranque'&&typeof v=='string'){arr=v;put('arr',v)}else if(k=='escondidas'&&Array.isArray(v)&&v.every(c=>typeof c=='string')){esc0=v;put('esc',v)}else if(k=='destino'&&v&&typeof v.t=='string'&&v.t.length<=200&&typeof v.em=='number'){dest=v;put('dest',v)}")
r("st.day=st.a?sol():st.n;save();draw()};","st.day=st.a?sol():st.n;save();aoMudar();draw()};")
r("put('lim',lim);","put('lim',lim);Sinc.avisar();"); r("put('arr',arr);","put('arr',arr);Sinc.avisar();")
s=s.replace("put('esc',esc0)","put('esc',esc0),Sinc.avisar()")
r("#cx{position:fixed","#dest{position:fixed;z-index:1;top:3vh;left:50%;width:36vw;margin-left:-18vw;padding:1.2vw 1.4vw;border-radius:1.6vw;background:#15171f;color:#fff;box-shadow:0 0 0 2px #ffffff40,0 12px 40px #0009;font-size:1.3vw;line-height:1.3}#dest[hidden]{display:none}#dest b{display:block;font-size:1.8vw;max-height:2.6em;overflow:hidden}#dest div{margin-top:.8vw;display:flex}#dest button{flex:1;height:3.6vw;border-radius:1.8vw;font:600 1.45vw Saira,sans-serif;color:#fff;background:none;border:2px solid #fff;margin:0}#dest #dest-s{background:#fff;color:#111;margin-right:12px}#cx{position:fixed")
r('<div id="cx" hidden></div>','<div id="dest" role="status" hidden><span>Destino enviado do iPhone</span><b id="dest-t"></b><div><button id="dest-s">Ir</button><button id="dest-n">Agora não</button></div></div><div id="cx" hidden></div>')
r("function balao(){const b=$('nova');b.hidden=!VNOVA||calada==VNOVA||!!panel;","""// destino vindo do iPhone: fica à espera até 12 horas, até se escolher
const porIr=()=>dest&&dest.em!==get('destFeito',0)&&Date.now()-dest.em<432e5;
function balao(){const e=$('dest');e.hidden=!porIr()||!!panel;e.style.left=S[st.s][0]=='norteo'?'19.6%':'';if(!e.hidden)$('dest-t').textContent=dest.t;const b=$('nova');b.hidden=!VNOVA||calada==VNOVA||!!panel||!e.hidden;""")
r("setInterval(()=>{if(st.a&&sol()!=st.day)","""aoMudar=()=>{if(Rumo.limite)Rumo.limite(lim);margem();balao()};balao();
$('dest-s').onclick=()=>{put('destFeito',dest.em);balao();
 // a janela do Norteo procura sozinha; fora dela, vai para a primeira app de navegação que aceite moradas (a do Norteo não aceita)
 const n=S[st.s][0]=='norteo',a=(slots&&slots[1]||[]).find(c=>c&&lab(c)&&c.indexOf('pt.rumo.app/')!=0);if(Rumo.destino)Rumo.destino(dest.t,n?'norteo':a?a.split('/')[0]:'')};
$('dest-n').onclick=()=>{put('destFeito',dest.em);balao()};
setInterval(()=>{if(st.a&&sol()!=st.day)""")
# ---- 2.4: fundo próprio no estilo do Norteo (a cena fica atrás do relógio, não atrás do mapa) e cartão da música que mostra o rádio
r("#bgs,#s{","#bgs.luz{filter:brightness(1.55) saturate(1.2)}#s.nt rect[fill='url(#g)']{fill-opacity:.58}#s.nt rect[width='672']{fill-opacity:.74!important}#s.nt.day rect[fill='url(#g)']{fill-opacity:.7}\n#bgs,#s{")
r("function ios(bk,mk,op){","""// onde está o centro de cada cena, e quanto se aperta para caber nos 748 px à esquerda do mapa
const FOCO={mar:430,tropical:1230},APERTO={estrada:.54,ponte:.56,circuito:.62,neve:.6,aurora:.6,ondas:.6,tunel:.7,degrade:.6};
const fundoDe=(k,d,sk)=>{const b=back(k,d);if(sk!='norteo')return b;const q=APERTO[k]||1,x=374-(FOCO[k]||960)*q;return`<g transform="translate(${x} 0) scale(${q} 1)">${b}</g><g transform="translate(${3840*q+x} 0) scale(${-q} 1)">${b}</g>`};
const ouvir=(x,y,w,h)=>btn('ouvir',T[tr][0]+', '+T[tr][1],rc(x,y,w,h,'transparent','class="f" rx="30"'));
function ios(bk,mk,op){""")
r("let h=mute?back(bk,st.day):'';const c=core","let h=mute?fundoDe(bk,st.day,sk):'';const c=core")
r("const bk=st.b+''+st.day+C[st.c][0]+foto.length;if(bk!=bgk){bgk=bk;$('bgs').innerHTML=back(B[st.b][0],st.day)}","const n=S[st.s][0]=='norteo',bk=st.b+''+st.day+n+C[st.c][0]+foto.length;s.classList.toggle('nt',n);if(bk!=bgk){bgk=bk;$('bgs').setAttribute('class',n&&!st.day&&!['retro','foto','mar','neve'].includes(B[st.b][0])?'luz':'');$('bgs').innerHTML=fundoDe(B[st.b][0],st.day,S[st.s][0])}")
r("+cmd(584,417,84,34)))","+ouvir(46,350,478,134)+cmd(584,417,84,34)))")
r("play=!!(m&&m.playing);T[0][0]=m?m.title||lab2(m.pkg):'Nada a tocar';T[0][1]=m?m.artist:SY.listener?'Abre uma app de música':'Ativa nas Definições';","play=m?!!m.playing:!!SY.musica;T[0][0]=m?m.title||lab2(m.pkg):'Rádio';T[0][1]=m?m.artist||(m.title?lab2(m.pkg):''):!SY.listener?'Toca para ativar':play?'A tocar':'Toca para ouvir';")
r(" else if(k=='conta')conta();",""" else if(k=='conta')conta();
 else if(k=='ouvir'){const m=SY.media,a=m?apps.find(x=>x[1].startsWith(m.pkg+'/')):0,c=a?a[1]:slots[0].find(x=>lab(x));if(!m&&!SY.listener)Rumo.sys('listener');else if(c)Rumo.launch(c);else choose(0,0)}""")
# ---- 2.5: diagnóstico do volume com mais linhas de cabeçalho
r("""<rect class="f" x="1400" y="30" width="236" height="76" rx="38" fill="url(#g)" stroke="var(--l)"/>${tx('Voltar',1518,79,32,mid,600)}""","""<rect class="f" x="1660" y="118" width="216" height="70" rx="35" fill="url(#g)" stroke="var(--l)"/>${tx('Voltar',1768,164,32,mid,600)}""")
r("DG().slice(0,16)","DG().slice(0,17)"); r("x0,212+i*32,25,i<3?","x0,206+i*31,24,i<8?")
# ---- 2.8: estrela da Mercedes em relevo e seis fundos a condizer, na cor do tema
r("['preto','Liso']]","['preto','Liso'],['aneis','Anéis'],['ambiente','Luz ambiente'],['grelha','Grelha de estrelas'],['horizonte','Horizonte'],['fibra','Fibra e cor'],['veloz','Velocidade']]")
# com 30 fundos são cinco filas
r("fu?98:","fu?76:"); r("fu?124+(i/6|0)*146","fu?124+(i/6|0)*117")
r("const badge=(i,z)=>","""// estrela com seis faces e aro cromado, desenhada num círculo de raio 100
const estrela=z=>{const P=(r,g)=>pt100(r,g),braco=(g,a,b)=>`<path d="M0 0L${P(17,g-60)}L${P(91,g)}Z" fill="url(#${a})"/><path d="M0 0L${P(17,g+60)}L${P(91,g)}Z" fill="url(#${b})"/><path d="M0 0L${P(91,g)}" stroke="#fff" stroke-width=".9" opacity=".75"/>`,aro=(r,w,c)=>`<circle r="${r}" fill="none" stroke="${c}" stroke-width="${w}"/>`;
 return`<g transform="translate(${X} ${Y}) scale(${z/200})">${aro(93.5,13,'#0b0d11')+aro(94,10.5,'url(#ec)')+aro(99,1.6,'#e9ecf2')+aro(88.6,1.8,'#f4f6fa')+aro(87.2,1.1,'#3a3f49')+braco(-90,'e1','e2')+braco(30,'e3','e4')+braco(150,'e4','e3')}</g>`};
const pt100=(r,g)=>(r*Math.cos(g*Math.PI/180)).toFixed(2)+' '+(r*Math.sin(g*Math.PI/180)).toFixed(2);
const badge=(i,z)=>LG[i]&&LG[i][0]=='Mercedes-Benz'?estrela(z*1.06):""")
r("+lg('dk','#0000','#000000d9')","+lg('dk','#0000','#000000d9')+lg('e1','#ffffff','#c9cdd6','#aeb4bf')+lg('e2','#8a909c','#6b717d','#4b515c')+lg('e3','#f7f8fb','#dfe2e9','#b9bec8')+lg('e4','#7d838f','#4d535e','#2f343d')+lg('ec','#f2f4f8','#a9afba','#6f7682','#dfe3ea','#8b919d','#f6f7fa')+lg('fan','#000000','#0b0d12','#1a1d25')+lg('fad','#cfd6df','#e9edf2','#c2c9d3')")
r(" else if(k=='preto')",""" else if(k=='aneis')h=rc(0,0,1920,720,`url(#${d?'kd':'kn'})`)+rc(0,0,1920,720,'url(#v)')+rc(0,0,1920,720,'url(#gl)','opacity=".55"')
  +[[-137,-43],[-40,-14],[-11,11],[14,40],[43,137],[140,166],[169,191],[194,220]].map(([a,b])=>`<path d="${sec(258,372,a,b)}" fill="url(#r)" opacity="${d?.5:.62}"/>`).join('')+`<circle cx="960" cy="360" r="384" fill="none" stroke="var(--a)" stroke-width="3" opacity=".7"/><circle cx="960" cy="360" r="246" fill="none" stroke="${d?'#fff':'#0008'}" stroke-width="10"/>`;
 else if(k=='ambiente'){const l=(p,w=1)=>[[70,.07],[36,.12],[16,.25],[5,1]].map(([q,o])=>`<path d="${p}" fill="none" stroke="var(--a)" stroke-width="${q*w}" opacity="${o}"/>`).join('');
  h=rc(0,0,1920,720,`url(#${d?'fad':'fan'})`)+`<path d="M0 330C420 250 700 250 960 300C1220 250 1500 250 1920 330V720H0Z" fill="${d?'#dde2e9':'#101218'}"/>`+l('M0 330C420 250 700 250 960 300C1220 250 1500 250 1920 330')+`<path d="M0 560C460 470 740 480 960 540C1180 480 1460 470 1920 560V720H0Z" fill="${d?'#c9d0d9':'#07080b'}"/>`+l('M0 560C460 470 740 480 960 540C1180 480 1460 470 1920 560',.7)+`<path d="M0 0H1920V60C1400 130 520 130 0 60Z" fill="${d?'#b9c1cc':'#050609'}"/>`+l('M0 60C520 130 1400 130 1920 60',.45)}
 else if(k=='grelha'){h=rc(0,0,1920,720,d?'#d5dae2':'#07080b')+rc(0,0,1920,720,'url(#gl)','opacity=".8"');for(let y=30,j=0;y<740;y+=54,j++)for(let x=j%2?64:32;x<1920;x+=64){const q=Math.min(1,Math.hypot(x-960,(y-360)*1.6)/1000),z=(8+q*12);h+=`<path transform="translate(${x} ${y}) scale(${z.toFixed(1)})" d="M0-1L.16-.09L.87.5L0 .19L-.87.5L-.16-.09Z" fill="${r()>.94?'var(--a)':d?'#8b94a1':'#aab0bb'}" opacity="${(.35+q*.5).toFixed(2)}"/>`}}
 else if(k=='horizonte'){h=rc(0,0,1920,720,`url(#${d?'fad':'fan'})`);if(!d)for(let i=0;i<110;i++)h+=`<circle cx="${r()*1920|0}" cy="${r()*330|0}" r="${(.7+r()*1.5).toFixed(1)}" fill="#fff" opacity="${(.2+r()*.6).toFixed(2)}"/>`;
  h+=[[1150,330,.10],[860,240,.16],[600,165,.26],[380,105,.4]].map(([x,y,o])=>`<ellipse cx="960" cy="470" rx="${x}" ry="${y}" fill="var(--a)" opacity="${o}"/>`).join('')+`<ellipse cx="960" cy="466" rx="230" ry="52" fill="#fff" opacity=".35"/><circle cx="960" cy="3060" r="2600" fill="${d?'#c3cad4':'#05070c'}"/>`+[[26,.16,'var(--a)'],[12,.4,'var(--a)'],[4,.95,'#ffd9d4']].map(([w,o,c])=>`<circle cx="960" cy="3060" r="2600" fill="none" stroke="${c}" stroke-width="${w}" opacity="${o}"/>`).join('')}
 else if(k=='fibra')h=rc(0,0,1920,720,`url(#${d?'kd':'kn'})`)+rc(0,0,1920,720,'url(#v)')+[[-60,300,.95],[270,56,.6],[350,18,.9],[1430,18,.9],[1480,56,.6],[1570,460,.95]].map(([x,w,o])=>`<path d="M${x+190} 0h${w}l-380 720h${-w}Z" fill="url(#r)" opacity="${o*(d?.75:.8)}"/>`).join('');
 else if(k=='veloz'){h=rc(0,0,1920,720,`url(#${d?'fad':'fan'})`)+rc(0,0,1920,720,'url(#gl)');for(let i=0;i<150;i++){const g=r()*Math.PI*2,a=250+r()*560,b=a+60+r()*420,c=Math.cos(g),q=Math.sin(g)*.72,w=r();h+=`<path d="M${960+a*c|0} ${360+a*q|0}L${960+b*c|0} ${360+b*q|0}" stroke="${w>.55?'var(--a)':d?'#7d8794':'#fff'}" stroke-width="${(1.5+w*5).toFixed(1)}" stroke-linecap="round" opacity="${(.2+r()*.65).toFixed(2)}"/>`}}
 else if(k=='preto')""")
r("degrade:.6}","degrade:.6,aneis:.8,ambiente:.62,horizonte:.6,veloz:.6}")
# ---- 2.9: fundos AMG
r("['veloz','Velocidade']]","['veloz','Velocidade'],['amg','AMG'],['pan','Panamericana']]")
# páginas de 24, com um botão em cima para passar de uma à outra
r("fu?76:","fu?98:"); r("fu?44+i%6*308.8","fu?44+(i-pagF*24)%6*308.8"); r("fu?124+(i/6|0)*117","fu?124+((i-pagF*24)/6|0)*146")
r("function sheet(){","let pagF=0;\nfunction sheet(){")
r(" L.forEach((x,i)=>{const three=panel=='s'"," if(panel=='b')h+=btn('pg',pagF?'Voltar aos primeiros fundos':'Mais fundos',`<rect class=\"f\" x=\"1508\" y=\"30\" width=\"144\" height=\"76\" rx=\"38\" fill=\"url(#g)\" stroke=\"var(--a)\" stroke-width=\"3\"/>${tx(pagF?'‹ Voltar':'Mais ›',1580,79,30,mid,600)}`);\n L.forEach((x,i)=>{if(panel=='b'&&(i/24|0)!=pagF)return;const three=panel=='s'")
r("if(k.startsWith('p:')){panel=k.slice(2);","if(k=='pg')pagF=(pagF+1)%Math.ceil(B.length/24);\n else if(k.startsWith('p:')){panel=k.slice(2);if(panel=='b')pagF=st.b/24|0;")
r("['retro','foto','mar','neve']","['retro','foto','mar','neve','amg','pan','torneado','garagem','costa','nevoeiro','trovoada','carbver']")
r(" else if(k=='preto')",""" else if(k=='amg'){const L='M0 100L52 0H88V100H58V78H40L28 100ZM58 56V28L44 56ZM100 100V0H138L153 50L176 0H214V100H184V48L161 100H143L130 48V100ZM318 0V24H256V76H284V64H268V44H314V100H250Q226 100 226 76V24Q226 0 250 0Z',am=(x,y,z,f,o='')=>`<path transform="translate(${x} ${y}) skewX(-12) scale(${z})" d="${L}" fill="${f}" fill-rule="evenodd" ${o}/>`;
  h=rc(0,0,1920,720,`url(#${d?'kd':'kn'})`)+rc(0,0,1920,720,'url(#v)')+rc(0,0,1920,720,'url(#gl)','opacity=".55"')
   +[0,1,2,3,4].map(i=>`<path d="M${1560+i*74} 0h${58-i*9}l-153 720h${i*9-58}Z" fill="url(#r)" opacity="${.9-i*.13}"/><path d="M${208+i*74-296} 0h${22+i*9}l-153 720h${-22-i*9}Z" fill="url(#r)" opacity="${.38+i*.13}"/>`).join('')
   +am(252,176,4.5,'#000','opacity=".5"')+am(244,166,4.5,`url(#${d?'e3':'e4'})`,`stroke="${d?'#8b929e':'#c9cdd6'}" stroke-width="1.1" opacity=".9"`)}
 else if(k=='pan'){h=rc(0,0,1920,720,d?'#b9c1cc':'#040507')+rc(0,0,1920,720,'url(#gl)','opacity=".9"');
  for(let i=-10;i<=10;i++){const x=960+i*92,c=i*7,w=26;h+=`<path d="M${x-w/2-c} 40H${x+w/2-c}L${x+w/2+c} 680H${x-w/2+c}Z" fill="url(#ec)" opacity="${d?1:.62}"/><path d="M${x+w/2-c-9} 40h9L${x+w/2+c} 680h-9Z" fill="#000" opacity=".5"/><path d="M${x-w/2-c} 40h3L${x-w/2+c+3} 680h-3Z" fill="#fff" opacity=".7"/>`}
  h+=rc(0,0,1920,44,d?'#8d96a3':'#0c0e13')+rc(0,676,1920,44,d?'#8d96a3':'#0c0e13')+rc(0,41,1920,5,'var(--a)')+rc(0,674,1920,5,'var(--a)')+rc(0,0,1920,720,'url(#v)')}
 else if(k=='preto')""")
r("veloz:.6}","veloz:.6,amg:.44,pan:.7}")
r("['pan','Panamericana']]","['pan','Panamericana'],['forjado','Carbono forjado'],['carbver','Carbono de cor'],['alcantara','Alcântara'],['torneado','Alumínio torneado'],['favo','Favo de mel'],['marmore','Mármore'],['xadrez','Xadrez'],['velocimetro','Velocímetro'],['garagem','Garagem'],['lisboa','Lisboa à noite'],['costa','Costa'],['nevoeiro','Nevoeiro'],['trovoada','Trovoada'],['mgig','Marca em metal'],['mluz','Marca em luz'],['mcanto','Marca no carbono']]")
r(" else if(k=='preto')",""" else if(k=='forjado'){h=rc(0,0,1920,720,d?'#cdd1d8':'#101217');const t=d?['#dfe2e7','#b9bec7','#f0f2f5','#a9afba']:['#1d2027','#2b2f38','#0a0b0e','#3b404b'];for(let i=0;i<420;i++){const x=r()*1960-20,y=r()*760-20,g=r()*6.3,a=32+r()*74,b=12+r()*32,c=Math.cos(g),q=Math.sin(g);h+=`<path d="M${x+a*c|0} ${y+a*q|0}L${x-b*q|0} ${y+b*c|0}L${x-a*c*.8|0} ${y-a*q*.8|0}L${x+b*q|0} ${y-b*c|0}Z" fill="${r()>.975?'var(--a)':t[r()*4|0]}" opacity="${(.35+r()*.5).toFixed(2)}"/>`}h+=rc(0,0,1920,720,'url(#v)')}
 else if(k=='carbver')h=rc(0,0,1920,720,`url(#${d?'kd':'kn'})`)+rc(0,0,1920,720,'url(#r)',`opacity="${d?.42:.5}"`)+rc(0,0,1920,720,'url(#v)');
 else if(k=='alcantara'){h=rc(0,0,1920,720,d?'#c4c7cd':'#1a1b1f');const w=['',''];for(let i=0;i<900;i++)w[r()>.5?1:0]+=`M${r()*1920|0} ${r()*720|0}l${r()*14-7|0} ${3+r()*9|0}`;h+=w.map((c,i)=>`<path d="${c}" stroke="${i?'#fff':'#000'}" stroke-width="2" opacity="${i?.09:.16}"/>`).join('');
  h+=['M0 190C500 120 700 60 960 60S1420 120 1920 190','M0 600C500 660 700 690 960 690S1420 660 1920 600'].map(c=>`<path d="${c}" fill="none" stroke="#000" stroke-width="16" opacity=".4"/>`+[-14,14].map(o=>`<path transform="translate(0 ${o})" d="${c}" fill="none" stroke="var(--a)" stroke-width="5" stroke-linecap="round" stroke-dasharray="20 13"/>`).join('')).join('')+rc(0,0,1920,720,'url(#v)')}
 else if(k=='torneado'){h=rc(0,0,1920,720,d?'#c3c8d0':'#343841');const c=(x,y)=>`<circle cx="${x}" cy="${y}" r="42" fill="url(#to)" stroke="${d?'#fff':'#0a0b0e'}" stroke-opacity=".45" stroke-width="1.5"/>`+[30,19,8].map(q=>`<circle cx="${x}" cy="${y}" r="${q}" fill="none" stroke="${d?'#5d6470':'#fff'}" stroke-opacity=".13" stroke-width="2"/>`).join('');h+=`<pattern id="tp${d?1:0}" width="62" height="124" patternUnits="userSpaceOnUse">${[[-31,-62],[31,-62],[93,-62],[0,0],[62,0],[-31,62],[31,62],[93,62],[0,124],[62,124]].map(q=>c(...q)).join('')}</pattern>`+rc(0,0,1920,720,`url(#tp${d?1:0})`);h+=rc(0,0,1920,720,'url(#v)')+rc(0,0,1920,720,'url(#gl)','opacity=".35"')}
 else if(k=='favo'){h=rc(0,0,1920,720,d?'#aab1bc':'#020203')+rc(0,0,1920,720,'url(#gl)','opacity=".9"');const x6=(x,y,z)=>`M${x} ${y-z}L${x+z*.866|0} ${y-z/2}V${y+z/2}L${x} ${y+z}L${x-z*.866|0} ${y+z/2}V${y-z/2}Z`;let a='';for(let y=0,j=0;y<800;y+=84,j++)for(let x=j%2?48:0;x<1980;x+=97)a+=x6(x,y,56);h+=`<path d="${a}" fill="none" stroke="${d?'#eef0f4':'#30353f'}" stroke-width="15"/><path transform="translate(0 -4)" d="${a}" fill="none" stroke="${d?'#fff':'#7d8593'}" stroke-width="2.5"/><path transform="translate(0 6)" d="${a}" fill="none" stroke="#000" stroke-width="3" opacity=".6"/>`+rc(0,0,1920,720,'url(#v)')}
 else if(k=='marmore'){h=rc(0,0,1920,720,d?'#eceef1':'#0a0b0e');for(let i=0;i<34;i++){let x=r()*1920,y=-20,c=`M${x|0} ${y}`,g=r()*160-80;const w=r();while(y<740){const n=x+g+r()*150-75,m=y+50+r()*70;c+=`Q${x+(r()*110-55)|0} ${(y+m)/2|0} ${n|0} ${m|0}`;x=n;y=m}h+=`<path d="${c}" fill="none" stroke="${w>.72?'var(--a)':d?'#8b919c':'#c5cad4'}" stroke-width="${w>.72?3:(1+r()*3).toFixed(1)}" opacity="${w>.72?.75:(.12+r()*.3).toFixed(2)}"/>`+(w>.6?`<path d="${c}" fill="none" stroke="${d?'#aeb4bf':'#8a92a0'}" stroke-width="${30+r()*50|0}" opacity=".07"/>`:'')}h+=rc(0,0,1920,720,'url(#v)')}
 else if(k=='xadrez'){h=rc(0,0,1920,720,d?'#d9dde3':'#0b0c10');for(let i=-3;i<24;i++)for(let j=0;j<8;j++)if((i+j)%2==0){const f=(u,v)=>`${u*90+v*22|0} ${v*92+Math.sin((u+v*.4)*.55)*26-10|0}`;h+=`<path d="M${f(i,j)}L${f(i+1,j)}L${f(i+1,j+1)}L${f(i,j+1)}Z" fill="${d?'#8c95a2':'#434954'}" opacity="${(.32+.5*Math.abs(Math.sin((i+j*.4)*.55))).toFixed(2)}"/>`}h+=rc(0,0,1920,720,'url(#gl)','opacity=".6"')+rc(0,0,1920,720,'url(#v)')}
 else if(k=='velocimetro'){const P=(q,g)=>`${960+q*.84*Math.cos(g*Math.PI/180)|0} ${690+q*.84*Math.sin(g*Math.PI/180)|0}`,A=(q,a,b)=>`M${P(q,a)}A${q*.84} ${q*.84} 0 0 1 ${P(q,b)}`,G=i=>-176+i*21.5;h=rc(0,0,1920,720,`url(#${d?'fad':'fan'})`)+rc(0,0,1920,720,'url(#gl)','opacity=".6"')+`<path d="${A(790,-178,-2)}" fill="none" stroke="${d?'#5d6673':'#c9cdd6'}" stroke-width="5"/><path d="${A(764,G(4),-2)}" fill="none" stroke="var(--a)" stroke-width="42"/>`;for(let i=0;i<=40;i++){const g=G(i/5);h+=`<path d="M${P(i%5?742:712,g)}L${P(784,g)}" stroke="${i>20?'#fff':d?'#3b424d':'#e9ecf2'}" stroke-width="${i%5?3:9}"/>`}
  for(let i=0;i<=8;i++){const[x,y]=P(640,G(i)).split(' ');h+=`<text x="${x}" y="${+y+19}" font-size="54" font-weight="700" text-anchor="middle" style="fill:${i>4?'var(--a)':d?'#3b424d':'#e9ecf2'}">${i*30}</text>`}h+=`<g class="agulha" style="transform:translate(960px,690px) rotate(-176deg)"><path d="M0 -46L612 -3V3L0 46Z" fill="var(--a)"/></g><circle cx="960" cy="690" r="58" fill="${d?'#dfe3ea':'#14171e'}" stroke="var(--a)" stroke-width="5"/>`}
 else if(k=='garagem'){const f=(u,v,m)=>`${960+u/v|0} ${m>0?330-330/v|0:400+320/v|0}`,H=m=>{let a='';for(let j=0;j<7;j++)for(let i=-9;i<=9;i++){const u=(i+(j%2)/2)*430,v=.8+j*.6;a+='M'+[[0,-.4],[215,-.2],[215,.2],[0,.4],[-215,.2],[-215,-.2]].map(([x,y])=>f(u+x,Math.max(.5,v+y),m)).join('L')+'Z'}return a},g=(a,o)=>[[22,.12,'var(--a)'],[11,.3,'var(--a)'],[4,1,d?'#fff':'#f4f7ff']].map(([w,q,c])=>`<path d="${a}" fill="none" stroke="${c}" stroke-width="${w}" opacity="${q*o}"/>`).join('');
  h=rc(0,0,1920,720,d?'#aeb5c0':'#07080b')+rc(0,330,1920,72,d?'#d5dae1':'#14171d')+g(H(1),1)+g(H(-1),.22)+`<path d="M0 330H1920M0 402H1920" stroke="${d?'#fff':'#2f3540'}" stroke-width="3"/>`}
 else if(k=='lisboa'){h=rc(0,0,1920,720,`url(#${d?'cd':'cn'})`);if(!d)for(let i=0;i<80;i++)h+=`<circle cx="${r()*1920|0}" cy="${r()*260|0}" r="1.4" fill="#fff" opacity="${(.2+r()*.6).toFixed(2)}"/>`;
  const L=(x,y)=>rc(x|0,y|0,5,6,d?'#fff':r()>.2?'#ffd58a':'#fff',`opacity="${(.4+r()*.6).toFixed(2)}"`);
  h+=`<path d="M0 420C120 350 260 340 380 390C470 420 560 470 640 500H0Z" fill="${d?'#8ea1b2':'#141b33'}"/><path d="M1300 500C1400 420 1520 372 1640 366C1760 366 1860 390 1920 404V500Z" fill="${d?'#7f927f':'#0e1526'}"/>`;
  for(let i=0;i<150;i++){const x=r()*560,m=x<380?395:395+(x-380)*.4;h+=L(x,m+6+r()*(492-m))}for(let i=0;i<34;i++)h+=L(1420+r()*480,440+r()*50);
  h+=`<g fill="${d?'#e8ebee':'#e9e4d8'}"><path d="M1652 366L1660 236H1666V366ZM1694 366L1686 236H1680V366ZM1652 230H1694V240H1652Z"/><path d="M1664 230L1668 172H1678L1682 230Z"/><path d="M1628 178L1670 172H1676L1718 178V186L1676 188H1670L1628 186Z"/><circle cx="1673" cy="162" r="9"/></g>`;
  const T=[720,1210],pr=d?'#b4452f':'#c94a30',ca=(a,b,x,z,q)=>`M${a} ${b}Q${x} ${z} ${q} ${b}`;h+=rc(0,500,1920,220,`url(#${d?'wd':'chn'})`)+rc(300,436,1330,11,pr)+rc(300,452,1330,4,pr)+T.map(x=>rc(x-17,196,9,330,pr)+rc(x+8,196,9,330,pr)+[210,270,335,400].map(y=>rc(x-17,y,34,7,pr)).join('')).join('')+`<path d="M300 436Q560 400 720 200Q965 640 1210 200Q1370 400 1630 436" fill="none" stroke="${pr}" stroke-width="5"/>`;
  for(let x=750;x<1200;x+=26){const t=(x-720)/490,y=(1-t)*(1-t)*200+2*t*(1-t)*640+t*t*200;h+=rc(x,y|0,2,436-y|0,pr,'opacity=".7"')}for(let x=310;x<1630;x+=44)h+=`<circle cx="${x}" cy="433" r="4" fill="${d?'#fff':'#ffe2a0'}"/>`+(d?'':rc(x-2,520+r()*30|0,4,40+r()*90|0,'#ffd58a','opacity=".22"'))}
 else if(k=='costa'){h=rc(0,0,1920,720,`url(#${d?'md':'en'})`)+`<circle cx="700" cy="400" r="${d?54:78}" fill="${d?'#fffbe6':'#ffd9a0'}"/>`+rc(0,420,1920,300,`url(#${d?'wd':'wn'})`);for(let i=0;i<46;i++){const y=430+i*i*.13|0,w=30+r()*120+i*2;h+=rc(700-w/2+(r()*70-35)|0,y,w|0,3+i*.06|0,d?'#fff':'#ffcf9a',`opacity="${(.6-i*.011).toFixed(2)}"`)}
  h+=`<path d="M1920 300L1700 318L1560 330L1530 372L1470 392L1452 440L1380 462L1352 520H1920Z" fill="${d?'#a98f70':'#3a1a2e'}"/><path d="M1920 380L1790 420L1700 500L1580 540L1530 640L1430 720H1920Z" fill="${d?'#8a7357':'#1d0d1c'}"/><path d="M0 470L130 500L210 580L330 620L380 720H0Z" fill="${d?'#8a7357':'#1d0d1c'}"/>`+(d?'':`<path d="M1624 176L0 -20V120Z" fill="#ffe9b8" opacity=".22"/><path d="M1636 176L1920 130V214Z" fill="#ffe9b8" opacity=".22"/>`)+`<path d="M1608 326L1616 196H1644L1652 326Z" fill="#f3efe8"/><path d="M1613 240H1647L1649 268H1611Z" fill="var(--a)"/>`+rc(1610,188,40,9,'#2a1a26')+rc(1619,164,22,25,'#ffe9b8')+'<path d="M1614 164L1630 148L1646 164Z" fill="var(--a)"/>'}
 else if(k=='nevoeiro'){h=rc(0,0,1920,720,`url(#${d?'ned':'nen'})`);(d?['#b7c7d4','#98adbd','#7690a3','#557286','#3a5668']:['#4a627c','#36495f','#263647','#182430','#0c141c']).forEach((c,i)=>h+=ridge(300+i*82,150-i*14,21+i*6,c)+`<ellipse cx="${[500,1400,800,1600,300][i]}" cy="${360+i*78}" rx="1100" ry="46" fill="${d?'#fff':'#a9bfd2'}" opacity="${.24-i*.03}"/><ellipse cx="${[1500,300,1500,500,1300][i]}" cy="${386+i*78}" rx="800" ry="30" fill="${d?'#fff':'#a9bfd2'}" opacity="${.22-i*.03}"/>`)}
 else if(k=='trovoada'){h=rc(0,0,1920,720,`url(#${d?'chd':'chn'})`);const t=d?['#8f9cab','#7b8999','#a4afbc']:['#1c2536','#26324a','#141b29'];for(let i=0;i<70;i++)h+=`<ellipse cx="${r()*1960|0}" cy="${r()*190-20|0}" rx="${120+r()*190|0}" ry="${40+r()*52|0}" fill="${t[i%3]}" opacity=".7"/>`;
  const ra=(x,y,n)=>{let c=`M${x} ${y}`,q='';for(let i=0;i<n;i++){x+=r()*76-38;y+=(560-y)/(n-i)*1;c+=`L${x|0} ${y|0}`;if(r()>.55&&i<n-2)q+=`M${x|0} ${y|0}l${r()*120-60|0} ${34+r()*30|0}l${r()*90-45|0} ${30+r()*30|0}`}return[[34,.10],[15,.25],[5,1]].map(([w,o])=>`<path d="${c}" fill="none" stroke="${o==1?'#fff':d?'#fff':'#9db8ff'}" stroke-width="${w}" opacity="${o}" stroke-linejoin="bevel"/>`).join('')+`<path d="${q}" fill="none" stroke="#dbe6ff" stroke-width="3" opacity=".8"/>`};
  h+=[[420,300],[1430,340]].map(([x,q])=>[1,.86,.72,.58,.44,.3,.16].map(m=>`<ellipse cx="${x}" cy="190" rx="${q*m|0}" ry="${170*m|0}" fill="#b9ccff" opacity=".045"/>`).join('')).join('')+ra(420,150,9)+ra(1430,150,10)+ra(742,170,8);for(let i=0;i<130;i++){const x=r()*1960|0,y=r()*660|0;h+=`<path d="M${x} ${y}l-9 34" stroke="${d?'#fff':'#9fb2cf'}" stroke-width="2" opacity=".28"/>`}h+=ridge(610,90,31,d?'#53606e':'#080c14')}
 else if(k=='preto')""")
r("+lg('e1',","""+`<linearGradient id="to" x2="1" y2="1"><stop stop-color="${st.day?'#fff':'#8d95a3'}"/><stop offset=".35" stop-color="${st.day?'#aab1bc':'#2b2f38'}"/><stop offset=".6" stop-color="${st.day?'#e9ecf0':'#6b7280'}"/><stop offset="1" stop-color="${st.day?'#a1a8b4':'#23262e'}"/></linearGradient>`+lg('e1',""")
r("amg:.44,pan:.7}","amg:.44,pan:.7,velocimetro:.44,garagem:.55,lisboa:.46,trovoada:.55}")
r("const FOCO={mar:430,tropical:1230}","const FOCO={mar:430,tropical:1230,costa:700}")
# o ponteiro do fundo Velocímetro segue o GPS
r("#bgs,#s{",".agulha{transition:transform .5s linear}\n#bgs,#s{")
r("function onGps(v,h){","""const kmh=()=>Math.min(240,spd===null?0:spd),agulha=()=>{document.querySelectorAll('.agulha').forEach(e=>{e.style.transform=`translate(960px,690px) rotate(${kmh()/30*21.5-176}deg)`})};
function onGps(v,h){""")
r("head=h;margem();if(ch)mini()}","head=h;margem();agulha();if(ch)mini()}")
r("Date.now()-gpsAt>8000){spd=null;margem()}","Date.now()-gpsAt>8000){spd=null;margem();agulha()}")
r("$('bgs').innerHTML=fundoDe(B[st.b][0],st.day,S[st.s][0])}","$('bgs').innerHTML=fundoDe(B[st.b][0],st.day,S[st.s][0]);agulha()}")
# no estilo do Norteo este fundo é liso: o mapa já mostra a velocidade
r("if(sk!='norteo')return b;const q=","""if(sk!='norteo')return b;if(k=='velocimetro')return rc(0,0,1920,720,`url(#${d?'fad':'fan'})`)+rc(0,0,1920,720,'url(#gl)','opacity=".5"');const q=""")
# com este estilo o fundo chama-se pelo que lá se vê
r("${tx(n+(on?', em uso':'')","${tx((panel=='b'&&x[0]=='velocimetro'&&S[st.s][0]=='norteo'?'Brilho':n)+(on?', em uso':'')")
# janela do Norteo com cantos redondos como os do iPhone
r("R(736,24,1160,672,30,","R(736,24,1160,672,56,")
# ---- 3.0: fundos com o símbolo da marca escolhida; no estilo do Norteo o símbolo centra-se na parte livre
r("const fundoDe=(k,d,sk)=>{","""function marcaFundo(k,d,n){const i=st.l,me=LG[i]&&LG[i][0]=='Mercedes-Benz',meu=i==23,Q=v=>[[91,-90],[v,-30],[91,30],[v,90],[91,150],[v,210]].map(([q,g])=>pt100(q,g)).join('L'),
  px=(x,y,z,f,o)=>meu?(logo?`<image href="${logo}" x="${x-z/2}" y="${y-z/2}" width="${z}" height="${z}" opacity="${o}"/>`:''):`<path transform="translate(${x-z/2} ${y-z/2}) scale(${z/24})" d="${LG[i][1]}" ${f(24/z)}/>`;
 let h=rc(0,0,1920,720,`url(#${d?'fad':'fan'})`);
 if(k=='mgig'){const x=n?374:960,z=n?LZ[i]*2.3:LZ[i]*4;return h+(me?`<g opacity="${d?.5:.42}" transform="translate(${x} 360) scale(${n?6.2:7.5}) translate(${-X} ${-Y})">${estrela(200)}</g>`:px(x,360,z,()=>`fill="${d?'#5b6473':'url(#me)'}" opacity=".26"`,.3))}
 if(k=='mluz'){const x=n?374:960,z=n?LZ[i]*1.95:LZ[i]*2.9;h+=rc(0,0,1920,720,'url(#gl)','opacity=".45"');if(meu)return h+px(x,360,z,()=>'',.4);
  return h+'<g class="neon">'+(d?[[30,.06],[16,.12],[8,.9],[2.5,1,'#fff']]:[[92,.045],[66,.06],[44,.08],[28,.13],[17,.24],[10,.95],[4,1,'#fff']]).map(([w,o,k])=>{const c=q=>`fill="none" stroke="${k||'var(--a)'}" stroke-width="${w*q}" opacity="${o}" stroke-linejoin="round"`;return me?`<g transform="translate(${x} 360) scale(${z/200})" ${c(200/z)}><circle r="95"/><path d="M${Q(13)}Z"/></g>`:px(x,360,z,c,1)}).join('')+'</g>'+(n?`<radialGradient id="sm"><stop offset=".5" stop-color="${d?'#e6e9ee':'#0a0507'}" stop-opacity="${d?.8:.86}"/><stop offset="1" stop-color="${d?'#e6e9ee':'#0a0507'}" stop-opacity="0"/></radialGradient><ellipse cx="376" cy="208" rx="330" ry="172" fill="url(#sm)"/>`+rc(40,344,672,146,d?'#e6e9ee':'#0a0507','rx="52" opacity=".72"'):'')}
 h+=rc(0,0,1920,720,`url(#${d?'kd':'kn'})`);const x=n?624:1480,y=n?600:560,z=n?1000:1400,c=d?'#9aa2ae':'#3a3f4a',b=d?'#f4f6fa':'#8b93a3';
 if(me)return h+`<g transform="translate(${x} ${y}) scale(${z/200})"><g opacity="${d?.25:.55}" transform="translate(1.2 1.6)"><circle r="95" fill="none" stroke="#000" stroke-width="11"/><path d="M${Q(17)}Z" fill="#000"/></g><circle r="95" fill="none" stroke="${c}" stroke-width="10"/><path d="M${Q(17)}Z" fill="${c}" stroke="${b}" stroke-width=".7"/><circle r="100" fill="none" stroke="${b}" stroke-width=".7"/><circle r="90" fill="none" stroke="var(--a)" stroke-width=".9"/></g>`;
 return h+(meu?'':px(x+9,y+12,z,()=>`fill="#000" opacity="${d?.25:.55}"`))+px(x,y,z,q=>`fill="${c}" stroke="${b}" stroke-width="${3*q}"`,.6)}
const fundoDe=(k,d,sk)=>{if(sk=='norteo'&&/^m(gig|luz|canto)$/.test(k))return marcaFundo(k,d,true);""")
# ao ligar o carro, quando o símbolo sai, a luz da marca acende aos poucos
r("#bgs,#s{","@keyframes acende{0%,12%{opacity:0}18%{opacity:.5}24%{opacity:.12}34%{opacity:.65}40%{opacity:.35}100%{opacity:1}}.acender .neon{animation:acende 2.8s ease-out both}\n#bgs,#s{")
r("function onGps(v,h){","function acender(){const e=$('bgs').parentNode;e.classList.add('acender');clearTimeout(acender.t);acender.t=setTimeout(()=>e.classList.remove('acender'),3200)}\nfunction onGps(v,h){")
# o play sem nenhuma app a responder abre a rádio: a última que tocou ou a primeira do botão Rádio
r("function acender(){","function abrirRadio(){const m=SY.media,a=m?apps.find(x=>x[1].startsWith(m.pkg+'/')):0,c=a?a[1]:slots&&slots[0].find(x=>lab(x));if(c){say('A abrir a rádio');Rumo.launch(c)}else choose(0,0);draw()}\nfunction acender(){")
# botões principais: um toque abre logo a app predefinida (a primeira), pressionar mostra as outras
r("else if(k[0]=='f')open=open==+k[1]?-1:+k[1];","else if(k[0]=='f'){const g=+k[1],c=slots&&slots[g].find(x=>lab(x));if(open==g&&!hold)open=-1;else if(hold||!c)open=g;else{open=-1;Rumo.launch(c)}}")
r("if(dn.k[0]=='x'||panel=='apps'","if(dn.k[0]=='x'||!panel&&/^f[0-4]$/.test(dn.k)||panel=='apps'")
# volume no ecrã, no estilo Relógio e Norteo: altifalante em baixo e − + no cartão
r("+voz(40,626,150,68)+dn(202,626,176,68)+pers(390,626,322,68)","""+voz(40,626,144,68)+dn(191,626,174,68)+btn('vol','Volume',`<circle class="f" cx="406" cy="660" r="34" fill="url(#g)" stroke="${som?'var(--a)':'var(--l)'}" stroke-width="${som?4:1.5}"/>`+ic('vol',406,660,38,'t'))+pers(447,626,265,68)""")
i=s.index("ic(vol?'vol':'mudo',112,417,76,'t')"); j=s.index(":capa(58,362,110)",i)
s=s[:i]+"""btn('v-','Baixar',`<circle class="f" cx="106" cy="417" r="44" fill="var(--l)"/><path class="i t" style="stroke-width:6" d="M88 417h36"/>`)+btn('v+','Subir',`<circle class="f" cx="646" cy="417" r="44" fill="var(--a)"/><path class="i" stroke="#fff" style="stroke-width:6" d="M628 417h36M646 399v36"/>`)+tx('Volume',180,398,28,'class="m"')+tx(vol,572,402,46,'text-anchor="end"',600)+R(180,428,392,18,9,'fill="var(--l)"')+R(180,428,392*Math.min(1,vol/vmax),18,9,'fill="var(--a)"')"""+s[j:]
r("clearTimeout(vt);if(panel)","clearTimeout(vt);if(Date.now()>volMao)volMao=0;if(panel)")
r("volOn=false;draw()},2000)","volOn=false;draw()},volMao?5000:2000)")
r("function act(k,hold){","""let volMao=0;
// d: 0 só mostra, -1 baixa, 1 sobe. É só o volume do Android: o botão e o volante do carro mandam no resto.
function volEcra(d){if(!window.Rumo||!Rumo.volume)return;const q=String(Rumo.volume(d)).split(',');volMao=Date.now()+5000;onVol(+q[0],+q[1]);if(q[2]=='nao'){volOn=false;say('O rádio não deixa mudar o volume daqui');draw()}}
function act(k,hold){if(k=='vol'&&volOn){volOn=false;clearTimeout(vt);draw();return}if(k=='vol'||k=='v-'||k=='v+'){open=-1;volEcra(k=='v-'?-1:k=='v+'?1:0);return}
""")
# segunda cópia das definições, no Android e gravada na hora: é a que manda ao abrir
r("const get=(k,d)=>{","""const COPIA=['launcher2','slots','arr','esc','dest','lim'],copiar=k=>{try{const v=localStorage.getItem(k);if(window.Rumo&&Rumo.copiar&&v!==null&&COPIA.indexOf(k)>=0)Rumo.copiar(k,v)}catch(e){}};
try{const c=JSON.parse(window.Rumo&&Rumo.copias?Rumo.copias():'{}');COPIA.forEach(k=>{if(typeof c[k]=='string')localStorage.setItem(k,c[k]);else copiar(k)})}catch(e){}
const get=(k,d)=>{""")
r("localStorage.setItem(k,JSON.stringify(v));return true}catch(e){return false}};\nconst N=","localStorage.setItem(k,JSON.stringify(v));copiar(k);return true}catch(e){return false}};\nconst N=")
r("localStorage.launcher2=JSON.stringify(st)}catch(e){}","localStorage.launcher2=JSON.stringify(st);copiar('launcher2')}catch(e){}")
# num rádio lento o temporizador atrasa-se: conta a duração verdadeira do toque
r("dn={k:dn0,x:e.clientX,","dn={k:dn0,t:e.timeStamp,x:e.clientX,")
r(" if(d.k&&keyAt(e)==d.k)act(d.k)});"," if(d.k&&keyAt(e)==d.k)act(d.k,e.timeStamp-d.t>600&&(d.k[0]=='x'||!panel&&/^f[0-4]$/.test(d.k)||panel=='apps'&&!pick&&!verEsc&&/^a\\d/.test(d.k)))});")
# fora da memória dos fundos: estes mudam com a marca
r("const back=(k,d)=>","const back=(k,d)=>/^m(gig|luz|canto)$/.test(k)?marcaFundo(k,d):")
r("+C[st.c][0]+foto.length;","+C[st.c][0]+foto.length+(/^m(gig|luz|canto)$/.test(B[st.b][0])?'m'+st.l+(st.l==23?logo.length:''):'');")
r("'trovoada','carbver']","'trovoada','carbver','mgig','mluz','mcanto']")
# o OnHorizon abre sempre; aqui escolhe-se uma app a mais
r("'Ao ligar o carro, abrir',lab(arr)||'Nenhuma app'","'Ao ligar o carro, abrir',!SY.home?'Falta ativar o OnHorizon em Autorizações':lab(arr)?'OnHorizon e depois '+lab(arr):'Só o OnHorizon'")
r("pick?[['Deixar vazio','']]","pick?[[pick[0]==9?'Só o OnHorizon':'Deixar vazio','']]")
# ---- 3.4: volume a deslizar o dedo para cima ou para baixo, sem procurar um botão; vale em todos os estilos
i=s.index("+voz(40,626,144,68)"); j=s.index("+pers(447,626,265,68)",i); s=s[:i]+"+voz(40,626,150,68)+dn(202,626,176,68)+pers(390,626,322,68)"+s[j+len("+pers(447,626,265,68)"):]
r("let volMao=0;","""let volMao=0,vy=null;
addEventListener('pointerdown',e=>{vy=!panel&&$('cx').hidden&&e.isPrimary&&!(e.target.closest&&e.target.closest('#nova,#dest'))?{y:e.clientY,x:e.clientX,on:false}:null});
addEventListener('pointermove',e=>{if(!vy||!e.isPrimary)return;const p=innerHeight/720,q=vy.y-e.clientY;
 if(!vy.on){if(Math.abs(q)<34*p||Math.abs(q)<1.5*Math.abs(e.clientX-vy.x))return;vy.on=true;dn=null;clearTimeout(ht);open=-1}
 const n=Math.trunc(q/(26*p));if(n){vy.y-=n*26*p;volEcra(n)}});
['pointerup','pointercancel'].forEach(t=>addEventListener(t,()=>{vy=null}));""")
r("-1 baixa, 1 sobe.","negativo baixa, positivo sobe.")
r("if(k=='vol'&&volOn){volOn=false;clearTimeout(vt);draw();return}if(k=='vol'||k=='v-'||k=='v+'){open=-1;volEcra(k=='v-'?-1:k=='v+'?1:0);return}","if(k=='v-'||k=='v+'){volEcra(k=='v-'?-1:1);return}")
# ---- 3.4: luz a correr no símbolo. O brilho roda numa camada só dele, para o rádio não ter de redesenhar o ecrã
r("['mcanto','Marca no carbono']","['mcanto','Marca no carbono'],['mgira','Luz a correr']")
s=s.replace("m(gig|luz|canto)","m(gig|luz|canto|gira)")
r("'mgig','mluz','mcanto'].includes","'mgig','mluz','mcanto','mgira'].includes")
r(" if(k=='mluz'){const x=n?374:960,z=n?LZ[i]*1.95:LZ[i]*2.9;h+=rc(0,0,1920,720,'url(#gl)','opacity=\".45\"');if(meu)return h+px(x,360,z,()=>'',.4);\n  return h+'<g class=\"neon\">'",""" if(k=='mluz'||k=='mgira'){const G=k=='mgira',al=G&&!me,x=n?374:960,z=(n?LZ[i]*1.95:LZ[i]*2.9)*(al?.6:1),ra=raio(n);h+=rc(0,0,1920,720,'url(#gl)','opacity=".45"');
  if(al)h+='<g class="neon fraco">'+[[28,.13],[10,.95],[4,1,'#fff']].map(([w,o,c])=>`<circle cx="${x}" cy="360" r="${ra}" fill="none" stroke="${c||'var(--a)'}" stroke-width="${w}" opacity="${o}"/>`).join('')+'</g>';if(meu)return h+px(x,360,z,()=>'',.4);
  return h+`<g class="neon${G?' fraco':''}">`""")
r("function marcaFundo(","""// raio do anel: o do símbolo da Mercedes; as outras marcas ganham um anel igual à volta
const raio=n=>95*360*(n?1.95:2.9)/200;
function marcaFundo(""")
r('<svg id="s" viewBox="0 0 1920 720"></svg>','<div id="gira" hidden></div><svg id="s" viewBox="0 0 1920 720"></svg>')
r(".agulha{","""#gira{position:fixed;pointer-events:none;will-change:transform;animation:gira 6s linear infinite;transition:opacity 1s}#gira[hidden]{display:none}#gira svg{display:block;width:100%;height:100%}@keyframes gira{to{transform:rotate(360deg)}}
.fraco{opacity:.55;transition:opacity 1s}.anda .fraco,#s .fraco{opacity:1}.anda #gira{opacity:0;animation-play-state:paused}.acender #gira{opacity:0;transition:none}
.agulha{""")
r("function acender(){","""// a luz só corre com o carro parado; a andar o símbolo fica aceso e quieto
let anda=false;function correLuz(){if(spd!==null)anda=anda?spd>=3:spd>5;document.body.classList.toggle('anda',anda)}
function porGira(){const e=$('gira'),k=B[st.b][0]=='mgira'&&!panel;e.hidden=!k;if(!k)return;const n=S[st.s][0]=='norteo',w=innerWidth,h=innerHeight,z=Math.max(w/1920,h/720),L=(raio(n)+50)*2*z,q=n+C[st.c][0]+w+'x'+h;if(q==e.q)return;e.q=q;
 e.style.width=e.style.height=L+'px';e.style.left=w/2+((n?374:960)-960)*z-L/2+'px';e.style.top=h/2-L/2+'px';const R=raio(n),c=2*Math.PI*R,D=R+50;
 e.innerHTML=`<svg viewBox="${-D} ${-D} ${2*D} ${2*D}">`+[[.2,60,.06],[.17,34,.14],[.14,16,.6],[.1,7,1,'#fff']].map(([l,g,o,b])=>`<circle r="${R}" fill="none" stroke="${b||'var(--a)'}" stroke-width="${g}" stroke-linecap="round" opacity="${o}" stroke-dasharray="${c*l} ${c*(1-l)}" transform="rotate(${-90-l*180})"/>`).join('')+'</svg>'}
addEventListener('resize',porGira);
function acender(){""")
r("e&&e.focus()}porMapa()}","e&&e.focus()}porMapa();porGira()}")
r("margem();agulha();if(ch)mini()}","margem();agulha();correLuz();if(ch)mini()}")
# 7 por fila, para os fundos caberem em duas páginas
r("(i/24|0)!=pagF","(i/28|0)!=pagF"); r("st.b/24|0","st.b/28|0"); r("Math.ceil(B.length/24)","Math.ceil(B.length/28)")
r("fu?288:","fu?248:"); r("fu?44+(i-pagF*24)%6*308.8","fu?44+(i-pagF*28)%7*264"); r("fu?124+((i-pagF*24)/6|0)*146","fu?124+((i-pagF*28)/7|0)*146")
r("lo?24:28,mid,on?700:500)}`)});","lo?24:fu?25:28,mid,on?700:500)}`)});")
# ---- onde ficou o carro: vai para a conta quando para, e o iPhone mostra-o
r("lim=get('lim',0),arr=get('arr',''),","lim=get('lim',0),lug=get('lug',true),arr=get('arr',''),")
r("const valores=()=>{const r={limite:lim,","const valores=()=>{const r={limite:lim,lugar:lug,")
r("else if(k=='arranque'&&typeof v=='string')","else if(k=='lugar'&&typeof v=='boolean'){lug=v;put('lug',v);if(window.lugarMudou)lugarMudou()}else if(k=='arranque'&&typeof v=='string')")
r("Sinc.ligar({carro:true,","""// sítio onde o carro parou: guarda-se até haver internet, e só o último
let lugP=get('lugP',null),lugA=false;
window.onParou=(la,lo,pr,em)=>{if(!lug||!Sinc.quem())return;lugP={la:+la.toFixed(6),lo:+lo.toFixed(6),pr:Math.round(pr),em};put('lugP',lugP);mandaLugar()};
window.lugarMudou=()=>{lugP=lug?null:{apagar:1};put('lugP',lugP);mandaLugar()};
async function mandaLugar(){if(!lugP||lugA||!Sinc.quem())return;lugA=true;const p=lugP;try{await Sinc.gravar('ondash-lugar',{lugar:p.apagar?null:p});if(lugP===p){lugP=null;put('lugP',null)}}catch(e){}lugA=false;if(lugP&&lugP!==p)mandaLugar()}
addEventListener('online',()=>mandaLugar());setInterval(mandaLugar,3e4);
Sinc.ligar({carro:true,""")
r("A lista de apps deste rádio também vai para a tua conta, para escolheres os atalhos no iPhone.</p>","Também vão para a tua conta a lista de apps deste rádio e o último sítio onde paraste, que podes desligar nas Definições.</p>")
r("'A lista de apps deste rádio também vai para a tua conta, para escolheres os atalhos no iPhone.'","'Também vão para a tua conta a lista de apps deste rádio e o último sítio onde paraste, que podes desligar nas Definições.'")
r("""<button type="button" class="ok" id="conta-c1">""","""<button type="button" id="conta-lug" style="width:100%;margin-bottom:12px">Guardar onde deixo o carro: ${lug?'sim':'não'}</button><button type="button" class="ok" id="conta-c1">""")
r("if(q){$('conta-c1').onclick","if(q){$('conta-lug').onclick=()=>{lug=!lug;put('lug',lug);Sinc.avisar();lugarMudou();conta(m)};$('conta-c1').onclick")
b_='podes desligar nas Definições'; s=s.replace(b_,'podes desligar aqui')
# ---- 3.6: rádio de origem: definições, ecrã principal e apps que já vinham no aparelho
r("sec1=0,verEsc=false;","sec1=0,verEsc=false,orig=null;")
r("lista=()=>pick?","lista=()=>orig?orig:pick?")
r("+tx(pick?'Escolher app para '","+tx(orig?'Rádio de origem':pick?'Escolher app para '")
r("+(pick?'':verEsc?tx(L.length?","+(orig?tx(SY.home?'O botão Home traz-te de volta ao OnHorizon':'O que já vinha no rádio',400,80,26,'class=\"m\"'):pick?'':verEsc?tx(L.length?")
r("+btn('close','Fechar',`<rect class=\"f\" x=\"1660\" y=\"30\"","+(orig||pick||verEsc?'':btn('dorig','Rádio de origem',`<rect class=\"f\" x=\"1290\" y=\"30\" width=\"350\" height=\"76\" rx=\"38\" fill=\"url(#g)\" stroke=\"var(--l)\"/>${tx('Rádio de origem',1465,79,32,mid,600)}`))+btn('close','Fechar',`<rect class=\"f\" x=\"1660\" y=\"30\"")
r("[['Geral'],['Autorizações'+(falta?': falta'+(falta>1?'m ':' ')+falta:'')],['Rádio']].map(([n],i)=>btn('z:p'+i,","[['Geral'],['Autorizações'+(falta?': falta'+(falta>1?'m ':' ')+falta:'')],['Rádio'],['Rádio de origem']].map(([n],i)=>btn(i==3?'dorig':'z:p'+i,")
r("pick=null;verEsc=false;diagOn=false;volOn=false","pick=null;verEsc=false;orig=null;diagOn=false;volOn=false")
r("open=-1;diagOn=false;verEsc=false;sec1=0;","open=-1;diagOn=false;verEsc=false;orig=null;sec1=0;")
r("function choose(g,i){loadApps();","function choose(g,i){loadApps();orig=null;")
r("panel=='apps'&&!pick&&!verEsc&&/^a","panel=='apps'&&!pick&&!verEsc&&!orig&&/^a",2)
r("A=lista()[i];if(!A);else if(pick","A=lista()[i];if(!A);else if(orig){closeAll();if(A[2]=='s')Rumo.sys('settings');else if(A[2]=='h')Rumo.casa(A[1]);else Rumo.launch(A[1])}else if(pick")
r(" else if(k=='f5'){loadApps();"," else if(k=='dorig'){orig=JSON.parse(Rumo.origem());verEsc=false;pick=null;panel='apps';page=0;open=-1}\n else if(k=='f5'){loadApps();orig=null;")
r("{loadApps();panel='apps';page=0;verEsc=true}","{loadApps();orig=null;panel='apps';page=0;verEsc=true}")
# ---- 1.7: o símbolo do arranque sai quando o ecrã está desenhado
r("refresh();draw();setInterval(refresh,1000);","refresh();draw();setInterval(refresh,1000);\n{const f=()=>requestAnimationFrame(()=>requestAnimationFrame(()=>{if(Rumo.pronto)Rumo.pronto()}));document.fonts&&document.fonts.ready?document.fonts.ready.then(f):f()}")
r("<script>\n","<script>\n"+open('sinc.js').read()+"\n")
s=re.sub(r"\.bar\{.*\n|^header,.*\n|^h1\{.*\n","",s,flags=re.M)
assert '?.' not in re.sub(r'\?\.\d','',s) and '??' not in s
s=s.replace(" format('woff2');"," format('woff2');font-display:swap;")
open('assets/index.html','w').write(s)
