from cad_rpc import *
import math
T=.6;F=.2;L=3.;R=L/(math.pi/2);RO=R+F/2;RI=R-F/2
A=.8;R2=R+A;RO2=RO+A;RI2=RI+A;L2=R2*math.pi/2
L3=(R-A)*math.pi/2; RO3=RO-A; RI3=RI-A; CORNER=.8
W=67.5+2*T-2*RO;H=93+2*T-2*RO;D=8.5;S=D-2*RO;LIP=6.
FR=W+2*L+S;LS=FR+W+L;SEAM=LS+S+L3;END=H+L+S+L2
lidcolors=['TopColor','BottomColor','BandColor','ButtonColor']
params=dict(panel_thickness=T,fold_thickness=F,fold_length=L,neutral_bend_radius=R,outer_bend_radius=RO,overlap_offset=A,return_fold_length=L2,seam_inner_fold_length=L3,corner_recess=CORNER,snap_head_width=1.7,snap_head_length=3.7,face_flat_width=W,back_flat_height=H,outer_body_depth=D,side_flat_width=S,seam_flat_start=SEAM,front_flat_start=FR,end_lip_start=END)
(root/'dimensions.json').write_text(json.dumps(params,indent=2))
def box(b,x,y,z,w,h,t,join=False,name=None):
 ex('solid.box',length=w,width=h,height=t,corner=[x,y,z],**({'operation':'join','targets':[b]} if join else {'body_name':b}),name=name or b)
def cut(b,x,y,z,w,h,t,name):ex('solid.box',length=w,width=h,height=t,corner=[x,y,z],operation='cut',targets=[b],name=name)
def clip(b,x,y,z,along='x',down=False):
 # z denotes supporting face; down is only used in the folded model.
 sw,sh,hw,hh=(1.2,3,1.7,3.7) if along=='x' else (3,1.2,3.7,1.7)
 box(b,x-sw/2,y-sh/2,z-1 if down else z-.01,sw,sh,1.01,True,'Integral snap stem')
 box(b,x-hw/2,y-hh/2,z-1.2 if down else z+1,hw,hh,.2,True,'Snap retaining head')
def slot(b,x,y,z,along='x'):
 w,h=(1.5,3.5) if along=='x' else (3.5,1.5)
 cut(b,x-w/2,y-h/2,z,w,h,2,'Aligned snap receiver')
def init(name):
 call('new_design',{'name':name})
 for n,v in params.items():ex('parameters.add',name=n,expression=f'{v:.10f} mm')
init('V5 fold-up Pokemon - flat ABS test net')
box('NetCore',0,0,0,W,H,T)
# Three 90deg web allowances and one wider return allowance.
box('NetCore',W-.001,0,0,L+.002,H,F,True,'Right-back fold')
box('NetCore',W+L,-RO+CORNER,0,S,H+2*RO-2*CORNER,T,True,'Right side')
box('NetCore',W+L+S-.001,A,0,L+.002,H-2*A,F,True,'Right-front fold')
box('NetCore',FR,A,0,W,H-2*A,T,True,'Front face')
box('NetCore',FR+W-.001,A,0,L+.002,H-2*A,F,True,'Left-front fold')
box('NetCore',LS,-RO+CORNER,0,S,H+2*RO-2*CORNER,T,True,'Left side')
box('NetCore',LS+S-.001,0,0,L3+.002,H,F,True,'Inside seam return fold')
box('NetCore',SEAM,0,0,LIP,H,T,True,'Internal seam receiver lap')
for y in [H*.2,H*.5,H*.8]:
 clip('NetCore',-A+3,y,T)
 slot('NetCore',SEAM+3,y,-.1)
# End covers. Larger lap radius puts the retaining flap outside the card cavity.
for top in [True,False]:
 fy=H-.001 if top else -L
 box('NetCore',.6,fy,0,W-1.2,L+.001,F,True,'Relieved end assembly fold')
 cy=H+L if top else -L-S
 box('NetCore',-RO+T,cy,0,W+2*(RO-T),S,T,True,'End cover')
 ry=H+L+S-.001 if top else -L-S-L2
 box('NetCore',0,ry,0,W,L2+.001,F,True,'Outside closure return fold')
 py=END if top else -L-S-L2-LIP
 box('NetCore',0,py,0,W,LIP,T,True,'External end locking flap')
 for x in [W*.25,W*.75]:
  clip('NetCore',x,py+3,T,along='y')
  slot('NetCore',FR+W-x,H-A-3 if top else A+3,-.1,along='y')
# 0.4mm face-down Pokeball inlay, with a structural perimeter border.
cut('NetCore',1,1,-.01,W-2,H-5.5,.41,'Back graphic inlay pocket')
box('TopColor',1,H/2+8,0,W-2,H/2-12.5,.4)
box('BottomColor',1,1,0,W-2,H/2-9,.4)
for b in ['TopColor','BottomColor']:
 ex('solid.cylinder',diameter=28,height=.6,base=[W/2,H/2,-.1],operation='cut',targets=[b],name='Emblem contour')
box('BandColor',1,H/2-8,0,W-2,16,.4)
ex('solid.cylinder',diameter=28,height=.4,base=[W/2,H/2,0],operation='join',targets=['BandColor'],name='Pokeball outer ring')
ex('solid.cylinder',diameter=20,height=.6,base=[W/2,H/2,-.1],operation='cut',targets=['BandColor'],name='Pokeball center recess')
ex('solid.cylinder',diameter=20,height=.4,base=[W/2,H/2,0],body_name='ButtonColor',name='Flush center color')
# V5 graphic face has no through-holes; seam studs project from its inside.
for b,c in [('NetCore','#76D9F4'),('TopColor','#F98C36'),('BottomColor','#76D9F4'),('BandColor','#F330F9'),('ButtonColor','#76D9F4')]:ex('appearance.assign',bodies=[b],color=c)
call('save',{'path':str(root/'fold-v5-flat.sc')});call('save',{'path':str(root/'fold-v5-flat.json')})
(root/'flat-measure.json').write_text(json.dumps(call('measure',{'summary':True}),indent=2))
(root/'flat-interference.json').write_text(json.dumps(ex('inspect.interference'),indent=2))
ex('solid.move',bodies=['NetCore']+lidcolors,translate=[35,45,0])
call('save',{'path':str(root/'fold-v5-print.sc')})
for fmt in ['step','3mf']:call('export',{'path':str(root/f'fold-v5-print.{fmt}'),'format':fmt})
for b in ['NetCore']+lidcolors:call('export',{'path':str(root/f'{b}.stl'),'format':'stl','bodies':[b]})
# Independent folded geometry, using the same neutral-axis lengths and quarter-circle bends.
init('V5 folded geometric validation - assumed neutral-axis radii')
box('Back',0,0,0,W,H,T)
box('Right',W+RO-T,-RO+CORNER,RO,T,H+2*RO-2*CORNER,S)
box('Front',0,A,D-T,W,H-2*A,T)
box('Left',-RO,-RO+CORNER,RO,T,H+2*RO-2*CORNER,S)
box('SeamLap',-A,0,A,LIP,H,T)
for y in [H*.2,H*.5,H*.8]:
 clip('Back',-A+3,y,T);slot('SeamLap',-A+3,y,A-.1)
# Bend annuli: axis Y, intersect exact quadrant.
def ybend(name,cx,cz,ro,ri,y,h,sx,sz):
 ex('solid.cylinder',radius=ro,height=h,axis='Y',base=[cx,y,cz],body_name=name)
 ex('solid.cylinder',radius=ri,height=h+.2,axis='Y',base=[cx,y-.1,cz],operation='cut',targets=[name])
 ex('solid.box',length=ro,width=h,height=ro,corner=[cx if sx>0 else cx-ro,y,cz if sz>0 else cz-ro],operation='intersect',targets=[name])
ybend('RightBackFold',W,RO,RO,RI,0,H,1,-1)
ybend('RightFrontFold',W,D-RO,RO,RI,A,H-2*A,1,1)
ybend('LeftFrontFold',0,D-RO,RO,RI,A,H-2*A,-1,1)
ybend('SeamFold',-A,RO,RO3,RI3,0,H,-1,-1)
def xbend(name,cy,cz,ro,ri,sy,sz):
 x0=.6 if 'Root' in name else 0; span=W-2*x0
 ex('solid.cylinder',radius=ro,height=span,axis='X',base=[x0,cy,cz],body_name=name)
 ex('solid.cylinder',radius=ri,height=span+.2,axis='X',base=[x0-.1,cy,cz],operation='cut',targets=[name])
 ex('solid.box',length=span,width=ro,height=ro,corner=[x0,cy if sy>0 else cy-ro,cz if sz>0 else cz-ro],operation='intersect',targets=[name])
for top in [True,False]:
 prefix='Top' if top else 'Bottom';y=H+RO-T if top else -RO
 box(prefix+'End',-RO+T,y,RO,W+2*(RO-T),T,S)
 py=H-A-LIP if top else A
 box(prefix+'Lap',0,py,D+A-T,W,LIP,T)
 for x in [W*.25,W*.75]:
  yy=H-A-3 if top else A+3
  clip(prefix+'Lap',x,yy,D+A-T,along='y',down=True)
  slot('Front',x,yy,D-1,along='y')
 xbend(prefix+'RootFold',H if top else 0,RO,RO,RI,1 if top else -1,-1)
 xbend(prefix+'ReturnFold',H-A if top else A,D-RO,RO2,RI2,1 if top else -1,1)
# 0.4mm face-down Pokeball inlay, with a structural perimeter border.
cut('Back',1,1,-.01,W-2,H-5.5,.41,'Back graphic inlay pocket')
box('TopColor',1,H/2+8,0,W-2,H/2-12.5,.4)
box('BottomColor',1,1,0,W-2,H/2-9,.4)
for b in ['TopColor','BottomColor']:
 ex('solid.cylinder',diameter=28,height=.6,base=[W/2,H/2,-.1],operation='cut',targets=[b],name='Emblem contour')
box('BandColor',1,H/2-8,0,W-2,16,.4)
ex('solid.cylinder',diameter=28,height=.4,base=[W/2,H/2,0],operation='join',targets=['BandColor'],name='Pokeball outer ring')
ex('solid.cylinder',diameter=20,height=.6,base=[W/2,H/2,-.1],operation='cut',targets=['BandColor'],name='Pokeball center recess')
ex('solid.cylinder',diameter=20,height=.4,base=[W/2,H/2,0],body_name='ButtonColor',name='Flush center color')
# V5 graphic face has no through-holes; seam studs project from its inside.

for b in ['Back','Front','Right','Left','TopEnd','BottomEnd','TopLap','BottomLap']:ex('appearance.assign',bodies=[b],color='#76D9F4')
ex('appearance.assign',bodies=['SeamLap'],color='#76D9F4')
for b,c in [('TopColor','#F98C36'),('BottomColor','#76D9F4'),('BandColor','#F330F9'),('ButtonColor','#76D9F4')]:ex('appearance.assign',bodies=[b],color=c)
call('save',{'path':str(root/'fold-v5-folded.sc')});call('save',{'path':str(root/'fold-v5-folded.json')})
call('export',{'path':str(root/'fold-v5-folded.step'),'format':'step'})
(root/'folded-interference.json').write_text(json.dumps(ex('inspect.interference'),indent=2))
(root/'folded-measure.json').write_text(json.dumps(call('measure',{'summary':True}),indent=2))
# 5.5 mm reference stack; inner seam reduces limiting stack space to 5.7 mm.
box('CardReference',W/2-33,H/2-45.5,1.9,66,91,5.5)
parts=lidcolors+['Back','Right','Front','Left','SeamLap','RightBackFold','RightFrontFold','LeftFrontFold','SeamFold','TopEnd','TopLap','TopRootFold','TopReturnFold','BottomEnd','BottomLap','BottomRootFold','BottomReturnFold']
(root/'card-clearance.json').write_text(json.dumps(ex('inspect.clearance',bodies=parts,against=['CardReference'],clearance=.3,nearest=1),indent=2))
call('save',{'path':str(root/'fold-v5-reference.sc')})
p.stdin.close();p.wait(timeout=30)
