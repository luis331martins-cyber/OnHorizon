"""Cria docs/ (página de instalação e app do iPhone) a partir do ecrã do carro. Correr depois de patch.py e build.sh."""
import base64,os,plistlib,re,shutil,uuid
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MF=open('AndroidManifest.xml').read(); V=re.search('versionName="([^"]+)',MF).group(1) # a mesma versão no rádio e no iPhone
COD=int(re.search(r'versionCode="(\d+)',MF).group(1)); URL='https://luis331martins-cyber.github.io/OnHorizon/'
s=open('assets/index.html').read()
css=s[s.index('<style>')+7:s.index('</style>')]
js=s[s.index('<script>')+8:s.index('</script></body>')]
sinc=open('sinc.js').read(); js=js.replace(sinc,'')
i=js.index("let bgk='';"); j=js.index('// ---- conta'); k=js.index("const NOMES=")
des=js[:i]+"let bgk='';\n"+js[k:js.index('\n',js.index('const porImagem='))]+'\n'
def r(a,b,n=1):
    global des
    assert des.count(a)==n,(des.count(a),a); des=des.replace(a,b)
# noutro endereço há outras apps: tudo com o seu próprio prefixo
# a segunda cópia é só do Android
i=des.index("const COPIA="); j=des.index("const get=(k,d)",i); des=des[:i]+"const copiar=()=>{};\n"+des[j:]
r("localStorage.getItem(k)","localStorage.getItem('ondash:'+k)"); r("localStorage.setItem(k,JSON.stringify(v))","localStorage.setItem('ondash:'+k,JSON.stringify(v))")
des=des.replace('localStorage.launcher2',"localStorage['ondash:st']")
r("s=$('s'),","s=null,"); r('href="icon/${encodeURI(c)}"','href="${ICO(c)}"')
r('mute||!Rumo.mapa?','true?'); r("loadApps=()=>{apps=JSON.parse(Rumo.apps())}","loadApps=()=>{}"); r("st.day=!!o.day}catch(e){}","st.day=!!o.day}catch(e){}") if 'st.day=!!o.day}catch(e){}' in des else None
r("lug=get('lug',true)","lug=get('lug',null)"); r("lim=get('lim',0),lug=get('lug',null),arr=get('arr',''),esc0=get('esc',[])","lim=get('lim',null),lug=get('lug',null),arr=get('arr',null),esc0=get('esc',null)") # até o carro dizer, não se sabe
des=re.sub(r"function sheet\(\)\{.*?\n return h\}\n","",des,flags=re.S)
des=re.sub(r"// versão nova: o balão.*?(?=let bgk)","",des,flags=re.S)
assert 'Rumo.' not in des,re.findall(r'.{30}Rumo\..{20}',des)
os.makedirs('docs/app',exist_ok=True)
open('docs/app/desenho.js','w').write('/* Gerado por iphone.py a partir do ecrã do carro. Não editar. */\n'+des)
shutil.copy('sinc.js','docs/app/sinc.js'); shutil.copy('iphone/app.js','docs/app/app.js'); [shutil.copy('assets/'+x,'docs/app/'+x) for x in os.listdir('assets') if x.endswith(('.woff2','.txt'))]
sv=re.search(r"#s\{.*?(--g1[^}]*)\}",css).group(1); dia=re.search(r"#s\.day\{([^}]*)\}",css).group(1)
regras='\n'.join(l for l in css.split('\n') if l.startswith(('#s text','.i{','.i.so','#s .lb'))).replace('#s','.s')
h=open('iphone/index.html').read().replace('/*SVG*/','.s{'+sv+'}.s.day{'+dia+'}\n'+regras)
open('docs/app/index.html','w').write(h.replace('?v=0','?v='+V).replace('data-v="0"','data-v="'+V+'"'))
open('docs/app/sw.js','w').write(open('iphone/sw.js').read().replace('v0','v'+V))
from PIL import Image
im=Image.open('logotipo.png').convert('RGBA'); f=Image.new('RGBA',im.size)
# o iPhone arredonda os cantos: o ícone tem de ser quadrado e opaco
px=im.load(); g=f.load()
for y in range(im.height):
    c=px[im.width//2,y] if y<130 or y>890 else px[128,y]
    for x in range(im.width): g[x,y]=(c[0],c[1],c[2],255)
f.alpha_composite(im); q=f.convert('RGB').resize((512,512),Image.LANCZOS); q.save('docs/icone.png'); q.resize((180,180),Image.LANCZOS).save('docs/app/icone.png')
shutil.copy('rumo.apk','docs/OnHorizon.apk'); shutil.copy('iphone/instalar.html','docs/index.html'); open('docs/.nojekyll','w').close()
u=lambda n:str(uuid.uuid5(uuid.NAMESPACE_URL,URL+n)).upper()
plistlib.dump({'PayloadContent':[{'FullScreen':True,'Icon':open('docs/app/icone.png','rb').read(),'IsRemovable':True,'Label':'OnHorizon','PayloadDisplayName':'OnHorizon','PayloadIdentifier':'pt.carro.inicio.icone','PayloadType':'com.apple.webClip.managed','PayloadUUID':u('icone'),'PayloadVersion':1,'Precomposed':True,'URL':URL+'app/'}],'PayloadDescription':'Põe o OnHorizon no ecrã principal. Não muda mais nada no iPhone.','PayloadDisplayName':'OnHorizon','PayloadIdentifier':'pt.carro.inicio.iphone','PayloadOrganization':'OnHorizon','PayloadRemovalDisallowed':False,'PayloadType':'Configuration','PayloadUUID':u('perfil'),'PayloadVersion':1},open('docs/OnHorizon.mobileconfig','wb'))
open('docs/versao.json','w').write('{"codigo":%d,"nome":"%s"}\n'%(COD,V))
