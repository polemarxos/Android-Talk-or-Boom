import os;HERE=os.path.dirname(os.path.abspath(__file__))
import sys
exec(open(HERE+'/mods.py').read())
R=int(sys.argv[1]);SP=int(sys.argv[2]);what=sys.argv[3]
import addon_utils;addon_utils.enable('io_scene_gltf2')
def model(n,sc,loc,rz=0):
    bpy.ops.import_scene.gltf(filepath=HERE+'/md/'+n+'/m.gltf');o=[x for x in bpy.context.selected_objects]
    e=bpy.data.objects.new('e',None);link(e);e.scale=(sc,)*3;e.location=loc;e.rotation_euler=(0,0,rz)
    for x in o:
        if x.parent is None:x.parent=e
    print(n,[tuple(round(v,2) for v in x.dimensions) for x in o])
if what=='wood':
    box(0,0,-.72,18,18,.2,WD,.02);top(9);shot('wood',int(R*.56),R,SP)
elif what=='radio':
    model('vintage_radio_transceiver',4,(0,0,0));
    bpy.context.view_layer.update();pts=[o.matrix_world@Vector(c) for o in S.collection.objects if o.type=='MESH' for c in o.bound_box];lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)];c=Vector([(a+b)/2 for a,b in zip(lo,hi)]);d=max(b-a for a,b in zip(lo,hi))
    S.render.film_transparent=True;cam.location=c+Vector((d*.5,-d*2.1,d*.7));cam.rotation_euler=(c-cam.location).to_track_quat('-Z','Y').to_euler();cd.lens=62;cd.dof.use_dof=False;KL.location=c+Vector((-3,-4,5));KL.rotation_euler=(c-KL.location).to_track_quat('-Z','Y').to_euler();shot('radio',R,R,SP)
else:
    case([('wires','A'),('keys','0'),('sw','dr'),('gauge','2'),('scope','2'),('btn','r0A0'),('pcb','A'),('sel','2')],wood=False,st='3y')
    Y0=2.18
    for c,x in zip('0459',(-.47,-.23,.12,.36)):seg(c,x,Y0,Z0+.054,.25)
    for d in(-.055,.055):cyl(-.055,d,Z0+.054,.016,.003,SEG,0)
    Y0=.0;X0=0
    SEG.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3
    tube([(.51-1.02-.37+i*.0074,-.63+.155+.15*math.sin(i*.19),.045) for i in range(101)],.005,TR,'POLY')
    box(0,2.2,-.74,16,12,.24,WD,.05)
    model('Sofa_01',9.5,(0,18,-4.6),0)
    box(0,24,5,60,.3,40,mat('wall',(.42,.33,.2),.9),0);box(0,10,-5.3,60,60,.1,mat('fl',(.07,.04,.025),.6),0)
    l=area((-7,16,9),3,900,(1,.6,.3),(0,19,-1));sph(-7,18,7.2,1.1,mat('lampg',(1,.7,.4),.5,em=(1,.55,.2),es=9))
    KL.location=(-4.5,-1,6);KL.rotation_euler=(Vector((0,0,0))-KL.location).to_track_quat('-Z','Y').to_euler();KL.data.energy=260;bg.inputs[1].default_value=.16;FL.data.energy=70
    p=Vector((1.2,-9.2,5.6));t=Vector((0,-.35,.6));cam.location=p;cam.rotation_euler=(t-p).to_track_quat('-Z','Y').to_euler();cd.type='PERSP';cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.lens=46;cd.dof.use_dof=True;cd.dof.focus_distance=(p-Vector((0,-1.2,0))).length;cd.dof.aperture_fstop=.55
    shot('hero',int(R*.5625),R,SP)
