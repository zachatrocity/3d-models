"""Native SolidCraft 0.30.0 replay; output directory via SOLIDCRAFT_OUTPUT."""
from cad_rpc import *

def box(body,x,y,z,l,w,h,op=None,label=None):
 ex('solid.box',length=l,width=w,height=h,corner=[x,y,z],name=label or body,
    **({'operation':op,'targets':[body]} if op else {'body_name':body}))
def cyl(body,x,y,z,d,h,op=None,label=None):
 ex('solid.cylinder',diameter=d,height=h,base=[x,y,z],name=label or body,
    **({'operation':op,'targets':[body]} if op else {'body_name':body}))
def report(name,value): (root/name).write_text(json.dumps(value,indent=2))
call('new_design',{'name':'Car movie player - generous shared cable enclosure'})
params={'wall':3,'floor_thickness':3,'base_height':47,'lid_thickness':3,'lid_clearance_diameter':3.4,
        'lid_pilot_diameter':2.6,'pi_pilot_diameter':2.1,'pi_standoff_height':6,
        'cable_exit_width':40,'cable_exit_height':19}
for n,v in params.items(): ex('parameters.add',name=n,expression=f'{v} mm')
report('dimensions.json',{'outer_mm':[160,110,50],'cavity_nominal_mm':[154,104,44],
  'parameters':params,'pi_origin':[80,65,9],'pi_hole_spacing':[58,23],
  'converter_provisional_envelope':{'corner':[15,15,12],'size':[65,40,25]},
  'adapter_provisional_envelope':{'corner':[80,30,9],'size':[45,35,20]},
  'note':'Fixed layout. Named dimensions drive individual features, not arbitrary whole-case resizing.'})
box('Base',0,0,0,160,110,'base_height')
ex('solid.fillet',body='Base',edges=[[0,0,23],[160,0,23],[160,110,23],[0,110,23]],radius=5)
box('Base','wall','wall','floor_thickness','160 mm - 2*wall','110 mm - 2*wall','base_height','cut','Open cavity')
# Four internal full-height screw pillars merge into adjacent walls.
for x in [4,146]:
 for y in [4,96]:
  box('Base',x,y,2.9,10,10,44.1,'join','Lid screw pillar')
  # Pillars bridge the 1mm gap to each sidewall via a narrow foot web.
  box('Base',x-1 if x==4 else x,y-1 if y==4 else y,3,11,11,44,'join','Pillar wall gusset')
  cyl('Base',x+5,y+5,35,'lid_pilot_diameter',13,'cut','Blind M3 tapping pilot')
# Open-top entry: lays in full cable assemblies before lid installation.
box('Base',-1,'55 mm - cable_exit_width/2','base_height - cable_exit_height',5,'cable_exit_width','cable_exit_height + 1 mm','cut','Shared USB and RCA exit')
# Pi Zero W mount: board underside at z=9, known 58 x 23 mm pattern.
for x in [83.5,141.5]:
 for y in [68.5,91.5]:
  cyl('Base',x,y,2.9,6,'pi_standoff_height + 0.1 mm','join','Pi support boss')
  cyl('Base',x,y,3.4,'pi_pilot_diameter',6,'cut','Blind M2.5 tapping pilot')
# Tie bridges: 5x3mm horizontal threading windows, no openings through floor.
# Pair them across converter body; two near cable entry anchor individual leads.
for x,y in [(20,8),(65,8),(20,58),(65,58),(9,30),(9,72),(105,15),(135,15)]:
 box('Base',x,y,2.9,10,8,7.1,'join','Cable or converter tie bridge')
 box('Base',x+2.5,y-1,4,5,10,3,'cut','Tie threading window')
# Low side intake slots, away from screw pillars.
for x in range(25,136,18):
 box('Base',x,-1,16,10,5,3,'cut','Front ventilation')
 box('Base',x,106,16,10,5,3,'cut','Rear ventilation')
# Mounting slots for narrow straps, in sidewalls. No projecting ears.
for x in [24,120]:
 for y in [-1,106]:box('Base',x,y,6,16,5,3,'cut','External mounting strap slot')
box('Lid',0,0,'base_height',160,110,'lid_thickness')
ex('solid.fillet',body='Lid',edges=[[0,0,48],[160,0,48],[160,110,48],[0,110,48]],radius=5)
for x in [9,151]:
 for y in [9,101]:cyl('Lid',x,y,46,'lid_clearance_diameter',5,'cut','M3 lid clearance')
for x in range(22,143,12):
 for y in [22,70]:box('Lid',x,y,46,3,18,5,'cut','Lid exhaust slot')
for b,c in [('Base','#284351'),('Lid','#DCB849')]:ex('appearance.assign',bodies=[b],color=c)
call('save',{'path':str(root/'assembled.sc')})
call('save',{'path':str(root/'assembled.json')})
report('build-measure.json',call('measure',{'summary':True}))
for fmt in ['step'] :call('export',{'path':str(root/f'assembly.{fmt}'),'format':fmt})
for b in ['Base','Lid']:
 for fmt in ['stl','step','3mf']:call('export',{'path':str(root/f'{b}.{fmt}'),'format':fmt,'bodies':[b]})
ex('solid.move',bodies=['Lid'],translate=[0,0,45])
call('save',{'path':str(root/'exploded.sc')})
p.terminate();p.wait()
