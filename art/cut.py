import os;HERE=os.path.dirname(os.path.abspath(__file__))
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
import os,glob
R=HERE+'/r/';O=HERE+'/../web/img/';os.makedirs(O,exist_ok=True)
N=800
def save(im,n,q=86):im.save(O+n+'.webp',quality=q,method=6)
def cut(dst,src,rect,reg=(-.5,-.5,.5,.5),f=6,oval=False):
    im=Image.open(R+src+'.png').convert('RGB');x0,y0,x1,y1=rect
    b=[round((x0-reg[0])*N),round((reg[3]-y1)*N),round((x1-reg[0])*N),round((reg[3]-y0)*N)]
    p=im.crop(b);m=Image.new('L',p.size,0);d=ImageDraw.Draw(m);g=[f,f,p.width-f-1,p.height-f-1];(d.ellipse if oval else d.rectangle)(g,fill=255);m=m.filter(ImageFilter.GaussianBlur(f/2.2));p.putalpha(m);save(p,dst)
for m,s in dict(wires='0',keys='0',sw='u0',gauge='0',scope='0',btn='r0A0',pcb='0',sel='0',blank='0').items():save(Image.open(R+f'{m}_{s}.png').convert('RGB'),m)
for i,c in enumerate('rbywkg'):
    y=.3-i*.132
    for s in 'ABX':cut(f'w_{c}{s}','wires_'+s,(-.46,y-.066,.46,y+.066))
k=(-.38,-.47,.38,.17)
for i in range(12):
    a,b=(i%3-1)*.24,.085-(i//3)*.157;cut(f'k{i}','keys_1',(a-.112,b-.074,a+.112,b+.074),k,4)
sd=(-.46,-.185,.46,.34);sr=(-.46,.2,.46,.34)
for i in range(5):a=-.36+i*.18;cut(f's{i}','sw_dr',(a-.085,-.18,a+.085,.19),sd,5)
for c,n,r in(('r','sw_dr',sd),('g','sw_ug',sr),('y','sw_uy',sr)):cut('l_'+c,n,(-.05,.22,.05,.32),r,5,True)
for i in range(12):cut(f'v{i}','gauge_'+str(i),(.205,-.235,.475,.035),(-.5,-.5,.5,.5) if i==0 else (.2,-.24,.48,.04),5,True)
for i in range(5):cut(f'p{i}','scope_'+str(i),(-.09,-.345,.09,-.165),(-.5,-.5,.5,.5) if i==0 else (-.4,-.35,.4,-.16),5,True)
B=(-.34,-.26,.12,.2);A=(-.5,-.5,.5,.5)
for c in 'rbyw':
    for p in '01':cut(f'b_{c}{p}',f'btn_{c}{p}A0',(-.335,-.255,.115,.195),A if c+p=='r0' else B,5,True)
cut('keyB','btn_r0B0',(.235,-.335,.465,-.085),(.23,-.34,.47,-.08),5)
for c in 'ryg':cut('lamp_'+c,'btn_r0A'+c,(.25,.07,.45,.27),(.24,.06,.46,.28),5,True)
SL=[(-.27,.1),(0,.1),(.27,.1),(-.27,-.24),(0,-.24),(.27,-.24)]
for n in range(8):
    x,y=SL[n%6];r=(x-.116,y-.139,x+.116,y+.139);cut(f'c{n}','pcb_A' if n<6 else 'pcb_B',r,A if n<6 else (-.4,-.05,.4,.25),3)
for i in range(8):cut(f't{i}','sel_'+str(i),(-.395,-.265,.075,.205),A if i==0 else (-.4,-.27,.08,.21),5,True)
# θήκη: 400 px ανά μονάδα -> 2200 px για 5.3
c0=Image.open(R+'case_0y.png').convert('RGB');W,H=c0.size;save(c0.resize((1000,2120),Image.LANCZOS),'case',84)
c3=Image.open(R+'case_3r.png').convert('RGB').resize((1000,212*1),Image.LANCZOS) if False else Image.open(R+'case_3r.png').convert('RGB')
sc=H/5.3;top=-2.12
def cc(dst,x0,y0,x1,y1):
    p=c3.crop([round((x+1.25)*sc) if k%2==0 else round((top-x)*sc) for k,x in enumerate((x0,y1,x1,y0))]);m=Image.new('L',p.size,0);ImageDraw.Draw(m).rectangle([4,4,p.width-5,p.height-5],fill=255);p.putalpha(m.filter(ImageFilter.GaussianBlur(2)));save(p,dst)
for i in range(3):a=.04+i*.25;cc(f'bat{i}',a-.12,-2.375,a+.13,-2.225)
cc('seal',.735,-2.385,.925,-2.215)
save(Image.open(R+'hero.png').convert('RGB'),'hero',84)
save(Image.open(R+'wood.png').convert('RGB'),'wood',72)
r=Image.open(R+'radio.png');r=r.crop(r.getbbox());r.thumbnail((420,420));save(r,'radio')
print(len(glob.glob(O+'*')),sum(os.path.getsize(x) for x in glob.glob(O+'*'))//1024,'KB')
