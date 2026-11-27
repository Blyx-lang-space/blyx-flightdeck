from pathlib import Path
import sys,subprocess,concurrent.futures,json,hashlib,time
import numpy as np
import iree.runtime as rt
from specs import specs
from fixtures import inputs
here=Path(__file__).resolve().parent
import os,shutil
compiler=shutil.which('iree-compile') or shutil.which('iree-compile.exe')
exporter=Path(os.environ['FLIGHTDECK']).resolve()
def run(cmd):return subprocess.check_output(list(map(str,cmd)),stderr=subprocess.PIPE,timeout=300)
def reference(spec,vals):
    # Evaluate in float64, keeping the width dimension explicit for broadcasting.
    def sumrow(x):return np.sum(x,axis=-1,keepdims=True)
    def logsoft(x):
        z=x-np.max(x,axis=-1,keepdims=True)
        return z-np.log(sumrow(np.exp(z)))
    env=dict(sig=lambda x:np.exp(-np.logaddexp(0,-x)),clip=np.clip,minimum=np.minimum,maximum=np.maximum,logsoft=logsoft,exp=np.exp,abs=np.abs,rsum=sumrow,mean=lambda x:np.mean(x,axis=-1,keepdims=True),log=np.log,log1p=np.log1p,tanh=np.tanh,sqrt=np.sqrt,choose=np.where,rounded=np.rint,sign=np.sign,rmax=lambda x:np.max(x,axis=-1,keepdims=True),rmin=lambda x:np.min(x,axis=-1,keepdims=True))
    env.update({n:v.astype('float64') for n,v in vals.items()})
    shape=next(iter(vals.values())).shape
    for step in spec['steps']:exec(step,{'__builtins__':{}},env)
    return [np.broadcast_to(env[n],shape) for n in spec['outputs']]
def host(arr,conf,backend):
    if backend=='cpu':return arr.to_host().copy()
    d=conf.device;buf=arr._buffer_view.get_buffer()
    stage=d.allocator.allocate_buffer(memory_type=int(rt.MemoryType.HOST_LOCAL|rt.MemoryType.DEVICE_VISIBLE),allowed_usage=int(rt.BufferUsage.TRANSFER_TARGET|rt.BufferUsage.MAPPING_SCOPED),allocation_size=buf.byte_length())
    sem=d.create_semaphore(0);done=rt.HalFence.create_at(sem,1)
    d.queue_copy(buf,stage,wait_semaphores=rt.HalFence.create_at(sem,0),signal_semaphores=done);done.wait()
    return stage.map().asarray(arr.shape,np.dtype(np.float32)).copy()
def graphs(r,c):
    body=[]
    for s in specs:
        graph=run([exporter,s['slug'],r,c]).decode().strip()
        assert graph.startswith('module {') and graph.endswith('}')
        body.append(graph[len('module {'):-1].replace('@main(', '@'+s['slug'].replace('-','_')+'('))
    source=here/f'flight-{r}-{c}.mlir';source.write_text('module {\n'+''.join(body)+'\n}',encoding='utf8')
    return source
def checks(r,c,kind,source):
    target='llvm-cpu' if kind=='cpu' else 'vulkan-spirv'
    dest=here/(source.stem+'-'+kind+'.vmfb')
    cmd=[compiler,source,'--iree-hal-target-backends='+target,'-o',dest]
    if kind=='cpu':cmd+=['--iree-llvmcpu-target-cpu=host']
    try:run(cmd)
    except subprocess.CalledProcessError as e:raise RuntimeError(e.stderr.decode(errors='replace')[:2200]) from e
    device='local-task' if kind=='cpu' else 'vulkan'
    conf=rt.Config(device)
    mod=rt.load_vm_flatbuffer_file(str(dest),driver=device)
    results=[]
    for i,s in enumerate(specs):
        for seed in (12,96):
            vals=inputs(s,r,c,seed+i)
            expected=reference(s,vals)
            out=mod[s['slug'].replace('-','_')](*vals.values())
            for n,value,ref in zip(s['outputs'],out,expected,strict=True):
                actual=host(value,conf,kind)
                np.testing.assert_allclose(actual,ref,atol=4e-5,rtol=4e-5,err_msg=f"{kind} {s['slug']} {n} {r}x{c}")
                results.append(dict(tool=s['slug'],backend=kind,rows=r,width=c,seed=seed,output=n,values=actual.size,max_abs=float(np.max(np.abs(actual-ref)))))
    print(kind,r,c,len(results),'output arrays passed',flush=True)
    return results
if __name__=='__main__':
    futures=[]
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        for r,c in [(2,7),(3,64),(1,1)]:
            src=graphs(r,c)
            for kind in ('cpu','vulkan'):futures.append(pool.submit(checks,r,c,kind,src))
        results=[v for f in futures for v in f.result()]
    (here/'results.json').write_text(json.dumps(results,indent=1),encoding='utf8')
    print(sum(a['values'] for a in results),'FP32 values checked',flush=True)
