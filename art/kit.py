import os;HERE=os.path.dirname(os.path.abspath(__file__))
import bpy,math,random,sys
from mathutils import Vector
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; T=HERE+'/tex/'
def link(o):S.collection.objects.link(o);return o
def mat(n,c=(.5,.5,.5),r=.5,m=0,em=None,es=0,tr=0,bump=0,wear=0,coat=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;nt=M.node_tree;p=nt.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
    if em:p.inputs['Emission Color'].default_value=(*em,1);p.inputs['Emission Strength'].default_value=es
    if tr:p.inputs['Transmission Weight'].default_value=tr
    if coat:p.inputs['Coat Weight'].default_value=coat
    tc=nt.nodes.new('ShaderNodeTexCoord')
    nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=9;nz.inputs['Detail'].default_value=10;nt.links.new(tc.outputs['Object'],nz.inputs['Vector'])
    mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=max(.04,r-.13);mr.inputs['To Max'].default_value=min(1,r+.17)
    nt.links.new(nz.outputs['Fac'],mr.inputs['Value']);nt.links.new(mr.outputs[0],p.inputs['Roughness'])
    if bump:
        n2=nt.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=260;nt.links.new(tc.outputs['Object'],n2.inputs['Vector'])
        b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.004;nt.links.new(n2.outputs['Fac'],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
    if wear:
        ge=nt.nodes.new('ShaderNodeNewGeometry');n3=nt.nodes.new('ShaderNodeTexNoise');n3.inputs['Scale'].default_value=30;n3.inputs['Detail'].default_value=8;nt.links.new(tc.outputs['Object'],n3.inputs['Vector'])
        bv=nt.nodes.new('ShaderNodeBevel');bv.inputs['Radius'].default_value=.022
        dt=nt.nodes.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';nt.links.new(bv.outputs[0],dt.inputs[0]);nt.links.new(ge.outputs['Normal'],dt.inputs[1])
        s1=nt.nodes.new('ShaderNodeMath');s1.operation='SUBTRACT';s1.inputs[0].default_value=1;nt.links.new(dt.outputs['Value'],s1.inputs[1])
        m1=nt.nodes.new('ShaderNodeMath');m1.operation='MULTIPLY_ADD';m1.inputs[1].default_value=9;nt.links.new(s1.outputs[0],m1.inputs[0]);nt.links.new(n3.outputs['Fac'],m1.inputs[2])
        rp=nt.nodes.new('ShaderNodeMapRange');rp.inputs['From Min'].default_value=.74;rp.inputs['From Max'].default_value=.8;nt.links.new(m1.outputs[0],rp.inputs['Value'])
        mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs['A'].default_value=(*c,1);mx.inputs['B'].default_value=(.42,.41,.39,1);nt.links.new(rp.outputs[0],mx.inputs['Factor']);nt.links.new(mx.outputs['Result'],p.inputs['Base Color'])
        ml=nt.nodes.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=.9;nt.links.new(rp.outputs[0],ml.inputs[0]);nt.links.new(ml.outputs[0],p.inputs['Metallic'])
    return M
def tex(n,f,sc,tint=None,met=0,rough=None):
    M=bpy.data.materials.new(n);M.use_nodes=True;nt=M.node_tree;p=nt.nodes.get('Principled BSDF');p.inputs['Metallic'].default_value=met
    tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,)*3;nt.links.new(tc.outputs['Object'],mp.inputs[0])
    def im(k,cs):
        i=nt.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(T+f+k+'.jpg');i.projection='BOX';i.projection_blend=.2;i.image.colorspace_settings.name=cs;nt.links.new(mp.outputs[0],i.inputs[0]);return i
    d=im('_d','sRGB');o=d.outputs[0]
    if tint:
        x=nt.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;x.inputs['B'].default_value=(*tint,1);nt.links.new(o,x.inputs['A']);o=x.outputs['Result']
    nt.links.new(o,p.inputs['Base Color']);r=im('_r','Non-Color');nt.links.new(r.outputs[0],p.inputs['Roughness'])
    n_=im('_n','Non-Color');nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=.8;nt.links.new(n_.outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],p.inputs['Normal']);return M
OL=tex('olive','green_metal_rust',.42,(1.5,1.5,1.35));WD=tex('wood','wood_table_worn',.16,(1.7,1.6,1.5))
PAN=mat('panel',(.018,.019,.02),.5,0,bump=.35,wear=1);PL=mat('plate',(.052,.055,.058),.46,.2,bump=.3,wear=1);AL=mat('alu',(.55,.55,.54),.33,1);ST=mat('steel',(.42,.42,.42),.26,1);DK=mat('dark',(.015,.015,.016),.45);RUB=mat('rubber',(.02,.02,.02),.7)
BR=mat('brass',(.75,.5,.2),.28,1);WH=mat('ink',(.72,.7,.64),.7);RED=mat('redp',(.55,.012,.01),.28,coat=.6);YE=mat('yel',(.75,.45,.02),.45,wear=1);KEY=mat('keyc',(.36,.35,.32),.5,bump=.2)
GL=mat('glass',(1,1,1),.03,0,tr=1);RG=mat('redglass',(.5,.0,.0),.1,0,tr=.6)
LR=mat('ledr',(.5,0,0),.2,em=(1,.0,.0),es=1.1);LG=mat('ledg',(0,.4,.05),.2,em=(.0,1,.04),es=.9);LO=mat('ledoff',(.12,.012,.01),.15,coat=1);SEG=mat('seg',(1,.02,0),.4,em=(1,.022,.008),es=7);SO=mat('sego',(.03,.004,.003),.4);CRT=mat('crt',(.004,.03,.012),.1,em=(.01,.16,.05),es=.06);TR=mat('trace',(.1,1,.3),.3,em=(.12,1,.32),es=9);LCD=mat('lcd',(.3,.42,.12),.25,em=(.32,.5,.1),es=.55);PCB=mat('pcb',(.006,.085,.03),.32,bump=.1,coat=.5)
WC={k:mat('w'+k,c,.32,coat=.4) for k,c in dict(r=(.5,.008,.008),b=(.01,.06,.42),y=(.75,.45,.01),w=(.68,.67,.62),k=(.012,.012,.012),g=(.01,.2,.04),n=(.16,.06,.02)).items()}
def bev(o,w,s=3):
    if w:
        b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=s;b.limit_method='ANGLE'
    for f in o.data.polygons:f.use_smooth=True
    if w:
        n=o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def box(x,y,z,sx,sy,sz,m,b=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m);return bev(o,b)
def cyl(x,y,z,r,h,m,b=.006,v=48,rot=(0,0,0),r2=None):
    if r2 is None:bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=(x,y,z),rotation=rot)
    else:bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=h,location=(x,y,z),rotation=rot)
    o=bpy.context.object;o.data.materials.append(m);return bev(o,b)
def sph(x,y,z,r,m,sz=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=r,location=(x,y,z));o=bpy.context.object;o.scale.z=sz;o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=True
    return o
def frame(x,y,z,sx,sy,h,t,m,b=.008):
    for a in(-1,1):box(x+a*(sx/2-t/2),y,z,t,sy,h,m,b);box(x,y+a*(sy/2-t/2),z,sx-2*t+.002,t,h,m,b)
FN=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf');FM=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')
def txt(s,x,y,z,size,m=WH,f=FN,rot=0,al='CENTER',ex=.0008):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=f;c.size=size;c.extrude=ex;c.align_x=al;c.align_y='CENTER';o=link(bpy.data.objects.new('t',c));o.location=(x,y,z);o.rotation_euler=(0,0,rot);c.materials.append(m);return o
def tube(pts,r,m,typ='BEZIER',cyc=False):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.resolution_u=20;c.use_fill_caps=True
    if typ=='BEZIER':
        s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
        for p,q in zip(s.bezier_points,pts):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    else:
        s=c.splines.new('POLY');s.points.add(len(pts)-1)
        for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc;c.materials.append(m);return link(bpy.data.objects.new('c',c))
def screw(x,y,z,r=.03,m=ST):
    cyl(x,y,z+.006,r,.018,m,.005,32);a=random.random()*3
    for k in(0,math.pi/2):box(x,y,z+.0148,r*1.25,r*.26,.004,DK,0,(0,0,a+k))
D7=dict(zip('0123456789',['abcdef','bc','abged','abgcd','fgbc','afgcd','afgedc','abc','abcdefg','abcdfg']))
def seg(ch,x,y,z,h):
    w=h*.52;t=h*.095;L=w-t*1.2;V=h/2-t*1.2
    for k,(px,py,ho) in dict(a=(0,h/2-t/2,1),g=(0,0,1),d=(0,-h/2+t/2,1),b=(w/2-t/2,h/4,0),c=(w/2-t/2,-h/4,0),f=(-w/2+t/2,h/4,0),e=(-w/2+t/2,-h/4,0)).items():
        l=(L if ho else V)/2;q=t/2;P=[(-l,0),(-l+q,q),(l-q,q),(l,0),(l-q,-q),(-l+q,-q)]
        if not ho:P=[(b,a) for a,b in P]
        me=bpy.data.meshes.new('s');me.from_pydata([(x+px+a+(py+b)*.12,y+py+b,z) for a,b in P],[],[tuple(range(6)) if ho else tuple(range(5,-1,-1))]);me.materials.append(SEG if k in D7[ch] else SO);link(bpy.data.objects.new('s',me))
