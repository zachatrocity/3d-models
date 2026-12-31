"""Dependency-free binary STL topology check; weld tolerance 0.00001 mm."""
import struct,json,pathlib,collections,hashlib
root=pathlib.Path(__file__).resolve().parents[1]
reports={}
for path in sorted((root/'exports').glob('*.stl')):
 raw=path.read_bytes();n=struct.unpack_from('<I',raw,80)[0];assert len(raw)==84+50*n
 vertices={};points=[];faces=[]
 for i in range(n):
  nums=struct.unpack_from('<12fH',raw,84+50*i);face=[]
  for k in [3,6,9]:
   v=tuple(nums[k:k+3]);key=tuple(round(c,5) for c in v)
   if key not in vertices:vertices[key]=len(points);points.append(v)
   face.append(vertices[key])
  faces.append(face)
 edges=collections.defaultdict(list);degenerate=0;vol=0
 parent=list(range(len(faces)))
 def find(a):
  while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
  return a
 for i,(a,b,c) in enumerate(faces):
  if len({a,b,c})<3:degenerate+=1
  for s,t in [(a,b),(b,c),(c,a)]:edges[tuple(sorted((s,t)))].append((i,s,t))
  a,b,c=points[a],points[b],points[c]
  vol+=(a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]))/6
 bad=sum(len(e)!=2 for e in edges.values());winding=0
 for ee in edges.values():
  if len(ee)==2:
   u,v=ee;parent[find(u[0])]=find(v[0]);winding+=int(u[1:]==v[1:])
 components=len({find(i) for i in range(n)})
 report={'triangles':n,'vertices':len(points),'connected_components':components,'non_two_manifold_edges':bad,'inconsistent_winding_edges':winding,'degenerate_triangles':degenerate,'signed_volume_mm3':vol,'bbox':{'min':[min(p[i] for p in points) for i in range(3)],'max':[max(p[i] for p in points) for i in range(3)]},'sha256':hashlib.sha256(raw).hexdigest(),'weld_tolerance_mm':1e-5}
 report['passed']=bad==0 and winding==0 and degenerate==0 and components==1 and vol>0
 reports[path.name]=report
(root/'checks'/'mesh-report.json').write_text(json.dumps(reports,indent=2)+'\n')
assert all(r['passed'] for r in reports.values()),reports
hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for d in ['source','exports','previews'] for p in sorted((root/d).glob('*')) if p.is_file()}
(root/'checks'/'sha256.json').write_text(json.dumps(hashes,indent=2)+'\n')
print(json.dumps(reports,indent=2))
