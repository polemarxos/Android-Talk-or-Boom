import base64,glob,os,json
F='node_modules/@fontsource/'
R={'greek':'U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF','latin':'U+0000-00FF,U+2000-206F,U+2212,U+20AC'}
css='';b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
for d,n,ws in[('sofia-sans-condensed','Sofia Sans Condensed',[400,700,900]),('tinos','Tinos',[400,700]),('fira-mono','Fira Mono',[700])]:
  for w in ws:
    for s in R:css+=f'@font-face{{font-family:"{n}";font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{b64(f"{F}{d}/files/{d}-{s}-{w}-normal.woff2")}) format("woff2");unicode-range:{R[s]}}}\n'
im=sorted(os.path.basename(p)[:-5] for p in glob.glob('web/img/*.webp'))
h=open('src.html').read().replace('/*FONTS*/',css).replace('/*IMGS*/[]',json.dumps(im))
open('web/index.html','w').write(h)
open('web/snd.js','w').write('window.SND='+json.dumps({os.path.basename(p)[:-4]:b64(p) for p in sorted(glob.glob('web/snd/*.mp3'))}))
print(len(h),len(im),'images')

# μία σελίδα με όλα μέσα, για το artifact
im={os.path.basename(p)[:-5]:b64(p) for p in glob.glob('web/img/*.webp')}
pre='<script>window.IM={};{const D='+json.dumps(im)+';for(const k in D){const b=atob(D[k]),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);IM[k]=URL.createObjectURL(new Blob([a],{type:"image/webp"}))}for(const k of["hero","wood"])document.documentElement.style.setProperty("--"+k,`url(${IM[k]})`)}</script>'
os.makedirs('one',exist_ok=True)
open('one/index.html','w').write(h.replace('<script src="snd.js"></script>',pre+'<script>'+open('web/snd.js').read()+'</script>'))
print('one',os.path.getsize('one/index.html')//1024,'KB')
