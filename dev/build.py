# claude.ai版の部品から、GitHub Pages用の一式を作る
import os,shutil,json,hashlib,re,time
W='/home/claude/shogi/web/';O='/home/claude/hyakka-kitan/';K='/home/claude/hk/'
keep={'.git','dev','README.md','.nojekyll'}
for f in os.listdir(O):
    if f not in keep:(shutil.rmtree if os.path.isdir(O+f) else os.remove)(O+f)
bad=re.compile(r'\.(wasm|bin|bak|py)$|^_|^icon-(180|512)\.png$')
fs=sorted(f for f in os.listdir(W) if os.path.isfile(W+f) and not bad.search(f))
for f in fs:shutil.copy(W+f,O+f)
for f in('icon-180.png','icon-192.png','icon-512.png','icon-mask-512.png'):shutil.copy(K+f,O+f)
h=open(W+'index.html').read()
a='<link rel="icon" href="icon.webp" type="image/webp">';assert a in h
h=h.replace(a,'<link rel="manifest" href="manifest.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="百花棋譚"><meta name="theme-color" content="#2c1733"><meta name="description" content="AIと指して、終わったら一緒に振り返る将棋アプリ">'+a,1).replace('claude:search','x-search')
h=h.replace('</body>','<script>if("serviceWorker"in navigator&&location.protocol=="https:"||location.hostname=="localhost")navigator.serviceWorker?.register("sw.js").catch(()=>{});if(location.search)history.replaceState(null,"",location.pathname);</script></body>',1)
open(O+'index.html','w').write(h)
json.dump({"id":"./","name":"百花棋譚","short_name":"百花棋譚","description":"AIと指して、終わったら一緒に振り返る将棋アプリ","lang":"ja","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#1b0f36","theme_color":"#2c1733","icons":[{"src":f"icon-{s}.png","sizes":f"{s}x{s}","type":"image/png"} for s in(192,512)]+[{"src":"icon-mask-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(O+'manifest.webmanifest','w'),ensure_ascii=False)
H={f:hashlib.md5(open(O+f,'rb').read()).hexdigest()[:10] for f in os.listdir(O) if os.path.isfile(O+f) and f!='sw.js'}
core=['./index.html','./ui.css']+['./'+x for x in re.findall(r'<script src="([^"]+)"',h)]+['./'+f for f in('eng.js','engine.json','lite.json','nn.json','hum.js','hum.json','humw.json','joseki.json','trend.json','zukan.json','problems.json','keisei.json','ic.webp','icon.webp','hero.webp') if f in H]
core=list(dict.fromkeys(core));s=open('/home/claude/net/sw.js').read()
s=s.replace('__V__',time.strftime('%m%d%H%M')+hashlib.md5(json.dumps(H,sort_keys=True).encode()).hexdigest()[:6]).replace('__CORE__',json.dumps(core)).replace('__HASH__',json.dumps({k:v for k,v in H.items()}))
open(O+'sw.js','w').write(s);print(len(H),round(sum(os.path.getsize(O+f) for f in H)/1e6,1),'MB',[c for c in core if not os.path.exists(O+c)])
