import os;HERE=os.path.dirname(os.path.abspath(__file__))
import sys
exec(open(HERE+'/mods.py').read())
R=int(sys.argv[1]);SP=int(sys.argv[2]);only=sys.argv[3:] 
L=[]
for s in '0ABX':L.append(('wires',s,None))
L+=[('keys','0',None),('keys','1',(-.38,-.47,.38,.17))]
L+=[('sw','u0',None),('sw','dr',(-.46,-.185,.46,.34)),('sw','ug',(-.46,.2,.46,.34)),('sw','uy',(-.46,.2,.46,.34))]
L+=[('gauge','0',None)]+[('gauge',str(i),(.2,-.24,.48,.04)) for i in range(1,12)]
L+=[('scope','0',None)]+[('scope',str(i),(-.4,-.35,.4,-.16)) for i in range(1,5)]
B=(-.34,-.26,.12,.2)
L+=[('btn','r0A0',None),('btn','r1A0',B)]+[('btn',c+p+'A0',B) for c in 'byw' for p in '01']+[('btn','r0B0',(.23,-.34,.47,-.08))]+[('btn','r0A'+c,(.24,.06,.46,.28)) for c in 'ryg']
L+=[('pcb','0',None),('pcb','A',None),('pcb','B',(-.4,-.05,.4,.25))]
L+=[('sel','0',None)]+[('sel',str(i),(-.4,-.27,.08,.21)) for i in range(1,8)]
L+=[('blank','0',None)]
import time
for m,s,r in L:
    if only and m not in only:continue
    t=time.time();clear();X0=Y0=0;MODS[m](s);top(1);shot(m+'_'+s,R,R,SP,r);print('DONE',m,s,round(time.time()-t),flush=True)
if not only or 'case' in only:
    for st in('0y','3r'):
        clear();case(st=st)
        top(5.3);k=R/800;H=int(2200*k);W=int(2200*k*2.5/5.3);shot('case_'+st,W,H,SP,None if st=='0y' else (-.5,-.5,.5,-.4));print('DONE case',flush=True)
