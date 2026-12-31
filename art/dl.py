import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import json,urllib.request,os,sys
def g(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'game-art'})).read()
os.makedirs('tex',exist_ok=True)
for n in ['green_metal_rust','rusty_painted_metal','metal_plate','wood_table_worn','blue_metal_plate']:
    f=json.loads(g('https://api.polyhaven.com/files/'+n))
    for k,s in[('Diffuse','d'),('Rough','r'),('nor_gl','n')]:
        if k in f: open(f'tex/{n}_{s}.jpg','wb').write(g(f[k]['2k']['jpg']['url']))
        else: print(n,list(f))
for n in ['cabin','cayley_interior','combination_room']:
    f=json.loads(g('https://api.polyhaven.com/files/'+n));open(f'tex/{n}.hdr','wb').write(g(f['hdri']['1k']['hdr']['url']))

for n in ['Sofa_01','vintage_radio_transceiver']:
    f=json.loads(g('https://api.polyhaven.com/files/'+n))['gltf']['1k']['gltf'];d='md/'+n+'/';os.makedirs(d,exist_ok=True);open(d+'m.gltf','wb').write(g(f['url']))
    for k,v in f['include'].items():os.makedirs(os.path.dirname(d+k),exist_ok=True);open(d+k,'wb').write(g(v['url']))
