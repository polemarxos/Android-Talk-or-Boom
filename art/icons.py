import os;HERE=os.path.dirname(os.path.abspath(__file__))
import sys
exec(open(HERE+'/mods.py').read())
R=int(sys.argv[1]);SP=int(sys.argv[2]);W=sys.argv[3:] or list('123456')
p_=SEG.node_tree.nodes['Principled BSDF'];p_.inputs['Emission Strength'].default_value=1.5;p_.inputs['Emission Color'].default_value=(1,0,0,1);p_.inputs['Base Color'].default_value=(.6,0,0,1)
CHR=mat('chr',(.03,.031,.033),.32,.6,coat=.5);PAPER=mat('paper',(.72,.66,.5),.7);BLK=mat('blk',(.012,.012,.013),.22,coat=.8)
def cam_(p,t,lens=50,f=None):
    p,t=Vector(p),Vector(t);cam.location=p;cam.rotation_euler=(t-p).to_track_quat('-Z','Y').to_euler();cd.type='PERSP';cd.sensor_fit='HORIZONTAL';cd.sensor_width=36;cd.lens=lens*2/3;cd.dof.use_dof=bool(f)
    if f:cd.dof.focus_distance=(t-p).length;cd.dof.aperture_fstop=f
def shape(pts,ex,bv,m,z=0):
    c=bpy.data.curves.new('sh','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ex;c.bevel_depth=bv;c.bevel_resolution=5;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(q[0],q[1],0,1)
    s.use_cyclic_u=True;c.materials.append(m);o=link(bpy.data.objects.new('sh',c));o.location=(X0,Y0,z);return o
def rr(w,h,r,tail=None):
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(13):a=math.radians(a0+i*7.5);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
        if tail and a0==180:P+=tail
    return P
def digits(s,x,y,z,h,st):
    n=0
    for c in s:
        if c==':':
            for d in(-.2,.2):cyl(x+n,y+d*h,z+.001,h*.06,.003,SEG,0)
            n+=st*.62
        else:seg(c,x+n+X0,y+Y0,z,h);n+=st
def bgplate(m=None):box(0,0,-.1,9,9,.1,m or WD,0)
def screws4(w,h,z,r=.05):
    for a in(-1,1):
        for b in(-1,1):screw(a*w,b*h,z,r)
def i1():   # κόκκινο κουμπί
    bgplate(PL);cyl(0,0,.0,1.02,.08,YE,.012,128)
    for i in range(18):a=i*math.pi/9;box(.88*math.cos(a),.88*math.sin(a),.041,.27,.14,.003,DK,0,(0,0,a+.7))
    cyl(0,0,.1,.74,.18,ST,.03,128);cyl(0,0,.27,.63,.28,RED,.09,128);screws4(1.12,1.12,-.05,.09);cam_((0,-2.1,5.2),(0,-.03,.1),62)
def i2():   # χρόνος και καλώδια
    bgplate(PL);box(0,0,.05,2.3,1.02,.3,DK,.06);box(0,0,.201,2.08,.8,.004,mat('s2',(.01,.002,.002),.1),0);digits('0:01',-.72,0,.206,.62,.44)
    for y,c in((.86,'b'),(-.8,'r'),(-1.02,'y')):tube([(-3,y+.1,.1),(-1.2,y,.16),(0,y-.05,.2),(1.2,y+.05,.16),(3,y-.1,.1)],.085,WC[c])
    tube([(-3,1.25,.1),(-1.1,1.12,.16),(.3,1.06,.2),(3,1.2,.1)],.085,WC['w']);cam_((0,-1.5,5.4),(0,0,.1),62)
def i3():   # μεταλλικό συννεφάκι ομιλίας με χρόνο
    bgplate();Y=.18;t=[(-.42,-.62+Y*0),(-.78,-1.05),(-.02,-.62)]
    o=shape(rr(2.3,1.36,.3,t),.16,.05,OL,.26);o.location.y=Y;global Y0;Y0=Y
    box(0,0,.47,1.9,.92,.06,DK,.03);box(0,0,.502,1.74,.76,.004,mat('s3',(.01,.002,.002),.1),0);digits('0:03',-.62,0,.507,.56,.385);Y0=0
    for a in(-1.02,1.02):
        for b in(-.5,.5):screw(a,b+Y,.47,.05)
    tube([(.75,.8,.36),(1.0,1.08,.45),(1.45,1.0,.3),(1.9,1.4,.1),(2.6,1.5,.08)],.055,WC['r']);tube([(.5,.8,.36),(.6,1.15,.45),(.95,1.4,.3),(1.3,2.2,.1)],.055,WC['b']);cam_((.05,-1.9,5.3),(.05,-.02,.15),52)
def i4():   # στρογγυλή βόμβα με φιτίλι
    bgplate();sph(0,-.18,.82,.86,BLK);R0=Vector((.42,.42,.62)).normalized()
    p=Vector((0,-.18,.82))+R0*.86;q=R0.to_track_quat('Z','Y').to_euler();cyl(*(p+R0*.02),.24,.22,ST,.02,64,q)
    fu=[p+R0*.1,p+R0*.35+Vector((.02,.05,0)),p+R0*.5+Vector((.18,-.02,0)),p+R0*.62+Vector((.32,-.2,.02))];tube([tuple(v) for v in fu],.05,mat('fuse',(.5,.42,.28),.9))
    e=fu[-1];F=mat('fl_',(1,.6,.1),.5,em=(1,.3,.02),es=6);sph(*e,.075,F);random.seed(2)
    for i in range(38):
        d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();a,b=random.uniform(.1,.2),random.uniform(.22,.5);tube([tuple(e+d*a),tuple(e+d*b+Vector((0,0,-.03)))],.007,F,'POLY')
    l=bpy.data.lights.new('p','POINT');l.energy=9;l.color=(1,.5,.15);l.shadow_soft_size=.1;o=link(bpy.data.objects.new('p',l));o.location=e;cam_((0.12,-3.2,4.9),(.2,.13,.8),50)
def i5():   # κομμένο κόκκινο καλώδιο
    bgplate(PL)
    for x,c in((-.62,'y'),(.62,'b')):tube([(x-.05,2.6,.12),(x+.06,.8,.18),(x-.06,-.8,.18),(x+.05,-2.6,.12)],.15,WC[c])
    tube([(0,2.6,.15),(.03,1.2,.25),(-.05,.42,.42)],.17,WC['r']);tube([(0,-2.6,.15),(-.04,-1.2,.25),(.07,-.42,.42)],.17,WC['r'])
    for i in range(9):
        a=i*.698;r=.075 if i else 0;s=.03*(1 if i%2 else .4)
        tube([(-.047+r*math.cos(a),.46,.42+r*math.sin(a)),(-.055+r*1.9*math.cos(a),.2+s,.44+r*1.9*math.sin(a))],.03,CU);tube([(.067+r*math.cos(a),-.46,.42+r*math.sin(a)),(.075+r*1.9*math.cos(a),-.2-s,.44+r*1.9*math.sin(a))],.03,CU)
    cam_((0,-1.6,5.2),(0,0,.2),64)
def phone(x,rot,kind):
    n0=set(S.collection.objects);w,h=1.02,1.98
    box(0,0,.07,w,h,.13,BLK,.05);box(0,0,.1365,w-.09,h-.1,.003,mat('scrn',(.004,.004,.005),.08) if kind else PAPER,0)
    if kind:
        cyl(0,.3,.14,.3,.01,YE,0,64);cyl(0,.3,.147,.23,.012,RED,.004,64);digits('0:09',-.27,-.42,.141,.26,.175)
    else:
        box(0,.72,.139,.7,.09,.002,DK,0)
        for i in range(9):box(-.05*(i%3),.5-i*.14,.139,.7-.1*(i%3),.035,.002,DK,0)
    e=bpy.data.objects.new('e',None);link(e)
    for o in set(S.collection.objects)-n0-{e}:o.parent=e
    e.location=(x,0,0);e.rotation_euler=(0,0,rot)
def i6():   # δύο κινητά με καλώδιο
    bgplate();phone(-.62,.14,1);phone(.62,-.14,0);tube([(-.8,1.0,.08),(-.8,1.3,.12),(-.3,1.42,.16),(.3,1.2,.16),(.75,1.38,.12),(.78,1.0,.08)],.05,WC['r']);cam_((0,-1.9,5.4),(0,.04,.1),58)
for k in W:
    clear();X0=Y0=0
    KL.location=(-3.2,2.2,5);KL.rotation_euler=(-KL.location).to_track_quat('-Z','Y').to_euler();KL.data.energy=300;FL.data.energy=90
    globals()['i'+k]();S.render.use_border=False;shot('icon'+k,R,R,SP)
