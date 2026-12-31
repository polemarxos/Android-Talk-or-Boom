import os;HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(HERE+'/kit.py').read())
import os,json
OUT=HERE+'/r/';os.makedirs(OUT,exist_ok=True)
LY=mat('ledy',(.7,.45,0),.2,em=(1,.5,.0),es=1.1);LB=mat('ledw',(.8,.8,.8),.2,em=(1,1,1),es=2)
DIAL=mat('dial',(.68,.65,.55),.6);NX=mat('nx',(.03,.014,.004),.15,em=(1,.3,.03),es=.05)
BC={'r':RED,'b':mat('bb',(.01,.05,.5),.28,coat=.6),'y':mat('by',(.8,.5,.01),.3,coat=.6),'w':mat('bw',(.75,.74,.7),.3,coat=.6)}
TRK=mat('trk',(.01,.17,.06),.3);RS=mat('res',(.62,.42,.2),.5);CU=mat('cu',(.72,.26,.1),.3,1);CBL=mat('cbl',(.01,.07,.45),.3,coat=.4);TAN=mat('tan',(.45,.18,.03),.4);CLR=mat('clr',(.85,.9,.9),.05,0,tr=.85)
P=.0;X0=Y0=0
_b,_c,_s,_t,_tu=box,cyl,sph,txt,tube
def box(x,y,z,*a,**k):return _b(x+X0,y+Y0,z,*a,**k)
def cyl(x,y,z,*a,**k):return _c(x+X0,y+Y0,z,*a,**k)
def sph(x,y,z,*a,**k):return _s(x+X0,y+Y0,z,*a,**k)
def txt(s,x,y,z,*a,**k):return _t(s,x+X0,y+Y0,z,*a,**k)
def tube(p,*a,**k):return _tu([(q[0]+X0,q[1]+Y0,q[2]) for q in p],*a,**k)
def plate(w=.985,h=.985):
    box(0,0,-.045,1.02,1.02,.03,PAN,.0);box(0,0,-.012,w,h,.03,PL,.012);random.seed(7)
    for a in(-1,1):
        for b in(-1,1):screw(a*(w/2-.045),b*(h/2-.045),.004,.021)
Z0=.003
def led(x,y,c=None,r=.019):cyl(x,y,Z0+.008,r*1.55,.022,ST,.004);sph(x,y,Z0+.018,r,c or LO)
def stat():led(.35,.445,None,.016)
def setb(x,y,w,h):box(x,y,Z0+.008,w+.03,h+.03,.02,ST,.008);box(x,y,Z0+.035,w,h,.05,DK,.014);txt('ΟΚ',x,y,Z0+.0605,h*.5,WH)
def m_wires(st):
    plate();stat()
    for s in(-1,1):box(s*.4,-.03,Z0+.03,.12,.82,.07,DK,.01)
    order='rbywkg';random.seed({'A':3,'B':11,'X':5}.get(st,1))
    for i in range(6):
        yy=.3-i*.132
        for s in(-1,1):cyl(s*.4,yy,Z0+.07,.036,.02,BR,.004,24);box(s*.4,yy,Z0+.0815,.055,.01,.004,DK,0,(0,0,random.random()*3))
        if st=='0':continue
        c=WC[order[i]];j=random.uniform(.012,.024)*random.choice((-1,1));z=Z0+.08
        if st!='X':tube([(-.385,yy,z),(-.32,yy,z+.015),(-.13,yy+j,z+.05),(.13,yy-j*.8,z+.05),(.32,yy,z+.015),(.385,yy,z)],.0245,c)
        else:
            tube([(-.385,yy,z),(-.3,yy,z+.015),(-.16,yy+j,z+.03),(-.07,yy+j*1.6,z-.03)],.0245,c);tube([(.385,yy,z),(.3,yy,z+.015),(.17,yy-j,z+.03),(.08,yy-j*1.7,z-.02)],.0245,c)
            tube([(-.075,yy+j*1.55,z-.028),(-.035,yy+j*1.7,z-.045)],.011,CU);tube([(.085,yy-j*1.6,z-.018),(.045,yy-j*1.9,z-.035)],.011,CU)
        for s in(-1,1):tube([(s*.385,yy,z),(s*.325,yy,z+.013)],.011,BR)
def m_keys(st):
    plate();stat();box(-.04,.3,Z0+.015,.74,.21,.045,DK,.015);box(-.04,.3,Z0+.038,.66,.145,.002,LCD,0);box(0,-.15,Z0+.004,.76,.64,.018,DK,.012)
    for i,k in enumerate('123456789*0#'):
        a,b=(i%3-1)*.24,.085-(i//3)*.157;d=.022 if st=='1' else 0;box(a,b,Z0+.035-d,.205,.128,.06,KEY,.016);txt(k,a,b,Z0+.066-d,.082,DK)
def m_sw(st):
    plate();stat();u=st[0]=='u';c={'0':None,'r':LR,'g':LG,'y':LY}[st[1]]
    for i in range(5):
        a=-.36+i*.18;yy=0;led(a,.27,c,.026);cyl(a,yy,Z0+.012,.066,.03,ST,.006,6);cyl(a,yy,Z0+.04,.042,.04,ST,.005)
        d=.7 if u else -.7;L=.2;cyl(a,yy+math.sin(d)*L/2,Z0+.05+math.cos(d)*L/2,.016,L,AL,.003,24,(-d,0,0),.026);sph(a,yy+math.sin(d)*L,Z0+.05+math.cos(d)*L,.03,AL);txt('ΑΒΓΔΕ'[i],a,-.205,Z0+.001,.075)
    setb(0,-.36,.32,.13)
def m_gauge(st):
    plate();stat();k=int(st);gx,gy=-.13,.1
    cyl(gx,gy,Z0+.02,.345,.055,ST,.014,96);cyl(gx,gy,Z0+.049,.31,.003,DIAL,0,96)
    for i in range(41):
        a=math.radians(225-i*270/40);L=.05 if i%4==0 else .025;r=.29-L/2;box(gx+r*math.cos(a),gy+r*math.sin(a),Z0+.0515,L,.009 if i%4==0 else .004,.001,RED if i>32 else DK,0,(0,0,a))
        if i%8==0:txt(str(i//8*20),gx+.19*math.cos(a),gy+.19*math.sin(a),Z0+.051,.055,DK)
    txt('PSI',gx,gy-.13,Z0+.051,.05,DK);box(.34,.25,Z0+.003,.23,.11,.006,YE,.003)
    vx,vy=.34,-.1;cyl(vx,vy,Z0+.03,.045,.06,ST,.005);t=k*math.pi/6
    tube([(vx+.1*math.cos(i*math.pi/16),vy+.1*math.sin(i*math.pi/16),Z0+.09) for i in range(32)],.019,RED,'POLY',True)
    for j in range(3):a=t+j*2*math.pi/3;box(vx+.05*math.cos(a),vy+.05*math.sin(a),Z0+.082,.1,.02,.014,RED,.004,(0,0,a))
    cyl(vx,vy,Z0+.09,.028,.03,BR,.005);sph(vx+.1*math.cos(t),vy+.1*math.sin(t),Z0+.115,.014,WC['w'])
    setb(-.13,-.375,.32,.12)
def m_scope(st):
    plate();stat();k=int(st);box(0,.155,Z0+.012,.88,.5,.04,DK,.03);box(0,.155,Z0+.033,.78,.4,.002,CRT,0)
    for i in range(1,10):box(-.39+i*.078,.155,Z0+.0345,.0018,.4,.0005,GR,0)
    for i in range(1,5):box(0,-.045+i*.08,Z0+.0345,.78,.0018,.0005,GR,0)
    for n,x in enumerate((-.3,0,.3)):
        for i in range(5):a=math.radians(210-i*60);txt(str(i+1),x+.128*math.cos(a),-.255+.115*math.sin(a),Z0+.001,.048)
        a=math.radians(210-k*60);cyl(x,-.255,Z0+.03,.075,.07,DK,.01,20);cyl(x,-.255,Z0+.066,.06,.006,AL,.002);box(x+.036*math.cos(a),-.255+.036*math.sin(a),Z0+.071,.045,.012,.004,RED,0,(0,0,a))
    setb(0,-.43,.26,.075)
GR=mat('gr',(0,.1,.04),.5,em=(.02,.3,.1),es=.4)
def m_btn(st):
    plate();stat();c,p,k,l=st;bx,by=-.11,-.03;cyl(bx,by,Z0+.008,.335,.03,YE,.006,96)
    for i in range(18):a=i*math.pi/9;box(bx+.287*math.cos(a),by+.287*math.sin(a),Z0+.0235,.09,.045,.002,DK,0,(0,0,a+.7))
    cyl(bx,by,Z0+.03,.24,.05,ST,.01,96);d=.05 if p=='1' else 0;cyl(bx,by,Z0+.085-d,.205,.09,BC[c],.03,96)
    cyl(.35,.17,Z0+.012,.075,.03,ST,.006,48);sph(.35,.17,Z0+.03,.052,{'0':mat('lof',(.09,.085,.08),.12,coat=1),'r':LR,'y':LY,'g':LG}[l],.8)
    kx,ky=.35,-.2;cyl(kx,ky,Z0+.015,.095,.035,ST,.01,64);cyl(kx,ky,Z0+.037,.062,.025,BR,.006,48);a=0 if k=='A' else -math.pi/2
    box(kx,ky,Z0+.09,.018,.07,.1,ST,.004,(0,0,a));o=box(kx,ky,Z0+.17,.045,.15,.022,ST,.01,(0,0,a));txt('Α',kx,ky+.135,Z0+.001,.06);txt('Β',kx+.122,ky,Z0+.001,.06)
SL=[(-.27,.1),(0,.1),(.27,.1),(-.27,-.24),(0,-.24),(.27,-.24)]
def comp(n,x,y,q):
    H=math.pi/2
    def leg(p):tube(p,.007,ST)
    if n==0:cyl(x,y,q+.06,.055,.19,CBL,.01,40,(0,H,0));cyl(x-.075,y,q+.06,.0555,.03,DK,.003,40,(0,H,0));cyl(x+.097,y,q+.06,.045,.004,AL,.001,32,(0,H,0));leg([(x-.09,y+.02,q+.06),(x-.125,y+.02,q)]);leg([(x-.09,y-.02,q+.06),(x-.125,y-.02,q)]);[box(x+.03+i*.03,y,q+.114,.014,.004,.002,WH,0) for i in range(2)]
    if n==1:cyl(x,y,q+.07,.085,.14,WC['k'],.012,48);cyl(x,y,q+.141,.07,.004,AL,0,48);[box(x,y,q+.1435,.11,.007,.001,DK,0,(0,0,H/2+j*H)) for j in(0,1)]
    if n==2:
        tube([(x+.068*math.cos(i*math.pi/20),y+.068*math.sin(i*math.pi/20),q+.045) for i in range(40)],.027,DK,'POLY',True)
        for i in range(22):
            a=i*2*math.pi/22;ca,sa=math.cos(a),math.sin(a);tube([(x+(.068+.035*math.cos(t))*ca,y+(.068+.035*math.cos(t))*sa,q+.045+.035*math.sin(t)) for t in [j*math.pi/6 for j in range(12)]],.0075,CU,'POLY',True)
    if n==3:
        cyl(x,y,q+.045,.034,.14,CLR,.002,32,(0,H,0));[cyl(x+s*.085,y,q+.045,.038,.045,ST,.005,32,(0,H,0)) for s in(-1,1)];tube([(x-.07,y,q+.045),(x+.07,y,q+.045)],.004,ST);[box(x+s*.09,y,q+.008,.05,.09,.016,BR,.004) for s in(-1,1)]
    if n==4:
        cyl(x,y,q+.045,.036,.15,RS,.014,40,(H,0,0));[cyl(x,y+.045-j*.03,q+.045,.0368,.014,WC[c],0,40,(H,0,0)) for j,c in enumerate('yrbk')];leg([(x,y+.12,q),(x,y+.1,q+.045),(x,y-.1,q+.045),(x,y-.12,q)])
    if n==5:box(x,y,q+.03,.2,.085,.06,ST,.041,);txt('8.000',x,y,q+.0605,.045,DK,FM)
    if n==6:
        box(x,y+.045,q+.012,.15,.12,.012,AL,.004);cyl(x,y+.07,q+.0185,.024,.002,DK,0);box(x,y-.03,q+.03,.15,.1,.05,DK,.007);[box(x+s*.05,y-.11,q+.02,.016,.07,.01,ST,.002) for s in(-1,0,1)]
    if n==7:cyl(x,y,q+.02,.072,.03,RED,.004,40);sph(x,y,q+.05,.06,LR,1);
def m_pcb(st):
    plate();stat();box(0,-.03,Z0+.012,.92,.86,.022,PCB,.006);q=Z0+.024;random.seed(5)
    for i in range(60):
        a,b=random.uniform(-.4,.4),random.uniform(-.42,.36);l=random.uniform(.06,.25);h=random.random()<.5
        if abs(a)+(l/2 if h else 0)<.45 and -.45<b-(0 if h else l/2) and b+(0 if h else l/2)<.39:box(a,b,q,l if h else .008,.008 if h else l,.001,TRK,0);cyl(a,b,q+.001,.009,.001,BR,0,16)
    box(-.05,.305,q+.025,.56,.105,.045,DK,.006)
    for i in range(12):
        for s in(-1,1):box(-.05-.255+i*.0464,.305+s*.066,q+.01,.016,.035,.014,ST,.002)
    for i,(x,y) in enumerate(SL):
        for s in(-1,1):tube([(x-.118,y+s*.142,q+.001),(x+.118,y+s*.142,q+.001)],.002,WH,'POLY');tube([(x+s*.118,y-.142,q+.001),(x+s*.118,y+.142,q+.001)],.002,WH,'POLY')
        if st!='0':comp({'A':[0,1,2,3,4,5],'B':[6,7,0,1,2,3]}[st][i],x,y,q)
def m_sel(st):
    plate();stat();k=int(st);x,y=-.16,-.03;cyl(x,y,Z0+.006,.255,.012,DK,.004,64)
    for i in range(8):a=math.pi/2-i*math.pi/4;txt(str(i+1),x+.302*math.cos(a),y+.302*math.sin(a),Z0+.001,.075)
    cyl(x,y,Z0+.045,.185,.08,KEY,.015,14);r=-k*math.pi/4;box(x,y,Z0+.095,.075,.35,.06,KEY,.014,(0,0,r));a=math.pi/2+r;box(x+.115*math.cos(a),y+.115*math.sin(a),Z0+.126,.016,.11,.004,RED,0,(0,0,r))
    for b in(.27,.075,-.12):box(.33,b,Z0+.01,.27,.165,.035,DK,.01);box(.33,b,Z0+.0285,.225,.12,.002,NX,0)
    setb(.33,-.35,.22,.13)
def m_blank(st):
    plate()
    for i in range(7):box(0,.24-i*.08,Z0+.001,.56,.03,.002,mat('hole',(.002,.002,.002),.9) if i==0 else bpy.data.materials['hole'],.0)
def strip(st):
    n,seal=int(st[0]),st[1]
    box(0,0,-.012,2.02,.235,.03,PL,.012)
    for a in(-.97,.97):screw(a,0,.004,.02)
    box(-.58,0,Z0+.002,.66,.15,.006,AL,.003);box(.29,0,Z0+.008,.82,.175,.024,DK,.01)
    for i in range(n):a=.04+i*.25;cyl(a,0,Z0+.05,.058,.2,mat('bat',(.03,.03,.035),.3,coat=.5) if i==0 else bpy.data.materials['bat'],.008,32,(0,math.pi/2,0));cyl(a+.07,0,Z0+.05,.0585,.05,BR,.004,32,(0,math.pi/2,0));cyl(a+.108,0,Z0+.05,.02,.02,ST,.003,24,(0,math.pi/2,0))
    box(.83,0,Z0+.002,.17,.15,.006,YE if seal=='y' else BC['r'],.003);txt('!',.83,0,Z0+.006,.12,DK if seal=='y' else WH)
def timer():
    box(0,0,-.012,2.02,.48,.03,PL,.012)
    for a in(-.965,.965):
        for b in(-.195,.195):screw(a,b,.004,.021)
    box(-.05,0,Z0+.02,1.26,.38,.06,DK,.02);box(-.05,0,Z0+.0505,1.16,.3,.002,mat('scr',(.008,.002,.002),.12),0)
    cyl(-.84,0,Z0+.03,.1,.07,DK,.01)
    for i in range(5):box(-.84,-.06+i*.03,Z0+.066,.12-.02*abs(i-2),.009,.004,ST,0)
    for i in range(3):led(.8,.12-.12*i)
MODS=dict(wires=m_wires,keys=m_keys,sw=m_sw,gauge=m_gauge,scope=m_scope,btn=m_btn,pcb=m_pcb,sel=m_sel,blank=m_blank)
BAY=[(s*.51,y) for y in(1.41,.39,-.63,-1.65) for s in(-1,1)]
OL=bpy.data.materials['olive'];WD=bpy.data.materials['wood']
def case(full=None,wood=True,st='0y'):
    global X0,Y0
    X0=Y0=0;CW,CH=2.34,5.14
    if wood:box(0,0,-.72,18,18,.2,WD,.02)
    box(0,0,-.32,CW,CH,.6,OL,.09);frame(0,0,.06,CW,CH,.18,.13,OL,.035);box(0,0,-.03,CW-.25,CH-.25,.03,PAN,.0)
    for y in(-1.6,1.6):
        for s in(-1,1):box(s*(CW/2+.02),y,-.2,.05,.34,.3,ST,.015);tube([(s*(CW/2+.045),y-.12,-.3),(s*(CW/2+.065),y-.12,-.08),(s*(CW/2+.065),y+.12,-.08),(s*(CW/2+.045),y+.12,-.3)],.018,ST)
    for s in(-1,1):
        for y in(-CH/2+.065,-.9,.9,CH/2-.065):screw(s*(CW/2-.065),y,.155,.026)
    Y0=2.18;timer();Y0=-2.3;strip(st)
    if full:
        for (a,b),(n,s) in zip(BAY,full):X0,Y0=a,b;MODS[n](s)
    X0=Y0=0
# world + lights
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;e=n.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(T+'combination_room.hdr');mp=n.nodes.new('ShaderNodeMapping');tc=n.nodes.new('ShaderNodeTexCoord');mp.inputs['Rotation'].default_value=(0,0,math.radians(200));n.links.new(tc.outputs['Generated'],mp.inputs[0]);n.links.new(mp.outputs[0],e.inputs[0]);bg=n.nodes.get('Background');n.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.42
KEEP=[]
def area(loc,size,en,col,tgt=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=en;l.color=col;o=link(bpy.data.objects.new('a',l));o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();KEEP.append(o);return o
KL=area((-3.6,3.6,4.2),1.4,230,(1,.84,.66));FL=area((4,-1,4),2.5,60,(.65,.8,1))
cd=bpy.data.cameras.new('c');cam=link(bpy.data.objects.new('c',cd));S.camera=cam;KEEP.append(cam)
def clear():
    for o in list(S.collection.objects):
        if o not in KEEP:bpy.data.objects.remove(o)
def top(h,w=None):
    cd.type='ORTHO';cd.dof.use_dof=False;cam.location=(0,0,6);cam.rotation_euler=(0,0,0);cd.ortho_scale=max(h,w or h);cd.sensor_fit='AUTO'
S.render.engine='CYCLES';S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='PNG'
def shot(name,W,H,spp,reg=None,ext=1):
    S.render.resolution_x=W;S.render.resolution_y=H;S.cycles.samples=spp;S.render.use_border=bool(reg);S.render.use_crop_to_border=True
    if reg:
        x0,y0,x1,y1=reg;S.render.border_min_x=x0+.5;S.render.border_max_x=x1+.5;S.render.border_min_y=y0+.5;S.render.border_max_y=y1+.5
    S.render.filepath=OUT+name+'.png';bpy.ops.render.render(write_still=True)
