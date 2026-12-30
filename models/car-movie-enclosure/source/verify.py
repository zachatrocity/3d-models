"""Fresh native reopening, rigid-part interference, and provisional-envelope checks."""
from cad_rpc import *
def data(r):
 return json.loads(next(c['text'] for c in r['content'] if c['type']=='text'))
def record(name,r):
 d=data(r);(root/name).write_text(json.dumps(d,indent=2));return d
call('open',{'path':str(root/'assembled.sc')})
d=record('native-design.json',call('inspect_design',{}))
assert not [f for f in d.get('timeline',[]) if f.get('error')]
assert not [p for p in d.get('params',[]) if p.get('error')]
m=record('native-measure.json',call('measure',{'summary':True}))
assert m['body_count']==2 and all(b['closed'] and b['volume_mm3']>0 for b in m['bodies'])
r=record('interference.json',ex('inspect.interference',bodies=['Base','Lid']))
assert not r['interferences'] and not r['unchecked'] and not r.get('truncated') and not r.get('budget_exceeded')
call('screenshot',{'path':str(root/'assembled.png'),'view':'iso','grid':False,'axes':False,'width':1200,'height':900})
call('screenshot',{'path':str(root/'cable-exit.png'),'view':'left','grid':False,'axes':False,'width':1000,'height':700})
# These boxes are NOT exact component models; they only test reserved space.
for name,corner,size in [('PiEnvelope',[80,65,9.1],[65,30,16]),('ConverterEnvelope',[15,15,12],[65,40,25]),('AdapterEnvelope',[80,30,9],[45,35,20])]:
 ex('solid.box',corner=corner,length=size[0],width=size[1],height=size[2],body_name=name)
r=record('envelope-clearance.json',ex('inspect.clearance',bodies=['Base','Lid'],against=['PiEnvelope','ConverterEnvelope','AdapterEnvelope'],clearance=.2))
assert not r['overlaps'] and not r['unchecked']
# No reference geometry is saved in the native print designs.
call('open',{'path':str(root/'exploded.sc')})
call('screenshot',{'path':str(root/'exploded.png'),'camera':{'target':[80,55,37],'yaw':-2.3,'pitch':.8,'distance':300},'grid':False,'axes':False,'width':1200,'height':1000})
ex('solid.move',bodies=['Lid'],translate=[180,0,0])
call('screenshot',{'path':str(root/'interior.png'),'view':'top','grid':False,'axes':False,'width':1400,'height':850})
p.terminate();p.wait()
