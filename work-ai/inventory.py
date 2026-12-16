#!/usr/bin/env python3
"""Read-only local AI inventory. No network except loopback HTTP; no secrets."""
import os, sys, json, shutil, subprocess, platform, pathlib, re, urllib.request, argparse
p=argparse.ArgumentParser()
p.add_argument('--root',action='append',default=[])
a=p.parse_args()
def run(cmd):
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=8)
        return (r.stdout+'\n'+r.stderr).strip()[:4000]
    except (OSError,subprocess.TimeoutExpired): return None
def api(port,path):
    try:
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open('http://127.0.0.1:'+str(port)+path,timeout=2) as r:
            d=json.load(r)
        if path=='/v1/models': return [{'id':x.get('id')} for x in d.get('data',[])]
        if path=='/api/tags': return [{'name':x.get('name'),'size':x.get('size')} for x in d.get('models',[])]
        return {'version':d.get('version')}
    except Exception: return None
report={'system':platform.system(),'architecture':platform.machine(),'cpu_threads':os.cpu_count(),'models':[],'binaries':[],'repositories':[],'apis':[],'scan_errors':0}
try:
    report['ram_bytes']=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')
except (ValueError,OSError,AttributeError): pass
report['gpu']=run(['nvidia-smi','--query-gpu=name,memory.total,driver_version','--format=csv,noheader'])
report['docker']=run(['docker','--version'])
report['compose']=run(['docker','compose','version'])
report['disk_free_bytes']=shutil.disk_usage('/').free
names={'llama-server','llama-cli','llama-bench','llama-embedding','llama-quantize','llama.cpp','ollama'}
bins=set()
for n in names:
    q=shutil.which(n)
    if q: bins.add(q)
roots=a.root or ['/']
skip={'/proc','/sys','/dev','/run','/var/lib/docker','/var/lib/containerd','/var/lib/kubelet','/System/Volumes/Data','/net'}
seen=set()
repos=set()
def err(e): report['scan_errors']+=1
for root in roots:
    for base,dirs,files in os.walk(root,followlinks=False,onerror=err):
        dirs[:]=[d for d in dirs if os.path.join(base,d) not in skip and d not in {'.git','node_modules','__pycache__'}]
        if 'CMakeLists.txt' in files and ('llama.cpp' in base.lower() or 'llama-tq' in base.lower()) and os.path.exists(os.path.join(base,'.git')): repos.add(base)
        for f in files:
            path=os.path.join(base,f)
            if f.lower().endswith('.gguf'):
                try:
                    st=os.stat(path)
                    key=(st.st_dev,st.st_ino)
                    if key in seen: continue
                    seen.add(key)
                    with open(path,'rb') as h: magic=h.read(8)
                    report['models'].append({'path':path,'bytes':st.st_size,'gguf_version':int.from_bytes(magic[4:8],'little') if magic[:4]==b'GGUF' else None})
                except OSError: report['scan_errors']+=1
            elif f in names and os.access(path,os.X_OK): bins.add(path)
for b in sorted(bins):
    report['binaries'].append({'path':b,'version':run([b,'--version']) if os.path.realpath(b) in {os.path.realpath(shutil.which(n) or '/nonexistent') for n in names} else 'not executed (discovered outside PATH)'})
for r in sorted(repos):
    report['repositories'].append({'path':r,'commit':run(['git','-C',r,'rev-parse','HEAD']),'describe':run(['git','-C',r,'describe','--tags','--always'])})
ports={8080,8081,8082,8000,8001,11434,1234,5000,8765}
listeners=run(['ss','-H','-ltn']) or ''
for line in listeners.splitlines():
    fields=line.split()
    if len(fields)>3:
        try: ports.add(int(fields[3].rsplit(':',1)[1]))
        except ValueError: pass
for port in sorted(ports):
    for path in ['/v1/models','/api/tags','/api/version']:
        result=api(port,path)
        if result is not None: report['apis'].append({'port':port,'endpoint':path,'result':result})
report['models'].sort(key=lambda x:x['path'])
report['scan_roots']=roots
report['excluded_paths']=sorted(skip)
print(json.dumps(report,ensure_ascii=False,indent=2))
