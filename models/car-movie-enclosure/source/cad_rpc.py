import subprocess,json,pathlib,os
root=pathlib.Path(os.environ.get('SOLIDCRAFT_OUTPUT', str(pathlib.Path(__file__).resolve().parent/'generated'))).resolve()
root.mkdir(parents=True,exist_ok=True)
p=subprocess.Popen([os.environ.get('SOLIDCRAFT_CLI','solidcraft-cli'),'mcp','--headless','--allow-path',str(root)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=open(root/'mcp.log','w'),text=True)
i=0
def rpc(method,params):
 global i
 i+=1;p.stdin.write(json.dumps(dict(jsonrpc='2.0',id=i,method=method,params=params))+'\n');p.stdin.flush()
 while True:
  line=p.stdout.readline()
  if not line:raise RuntimeError('MCP exited')
  d=json.loads(line)
  if d.get('id')==i:break
 if 'error' in d or d.get('result',{}).get('isError'):raise RuntimeError(d)
 return d['result']
def call(name,args):
 r=rpc('tools/call',dict(name=name,arguments=args));print(name, 'image saved' if name=='screenshot' else json.dumps(r)[:4000],flush=True);return r
def ex(command,**params):return call('execute',dict(command=command,params=params))
rpc('initialize',{'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'car-movie-enclosure','version':'1'}})
p.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n');p.stdin.flush()
(root/'tools.json').write_text(json.dumps(rpc('tools/list',{}),indent=2))
