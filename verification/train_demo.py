from test_gpu import here,compiler,exporter,run,host
import iree.runtime as rt
import numpy as np,json
from pathlib import Path
weights=3
parts=[]
for slug,r,w,name in [('logistic-loss',32,1,'loss'),('momentum-step',3,1,'step')]:
    src=run([exporter,slug,r,w]).decode().strip()
    parts.append(src[len('module {'):-1].replace('@main(', '@'+name+'('))
driver="""func.func @train(%x: tensor<32x3xf32>, %y: tensor<32x1xf32>, %w: tensor<3x1xf32>, %v: tensor<3x1xf32>) -> (tensor<3x1xf32>, tensor<3x1xf32>, tensor<32x1xf32>) {
  %z = stablehlo.dot_general %x, %w, contracting_dims = [1] x [0] : (tensor<32x3xf32>, tensor<3x1xf32>) -> tensor<32x1xf32>
  %loss, %error = func.call @loss(%z,%y) : (tensor<32x1xf32>, tensor<32x1xf32>) -> (tensor<32x1xf32>, tensor<32x1xf32>)
  %dw = stablehlo.dot_general %x, %error, contracting_dims = [0] x [0] : (tensor<32x3xf32>, tensor<32x1xf32>) -> tensor<3x1xf32>
  %n = stablehlo.constant dense<32.0> : tensor<3x1xf32>
  %g = stablehlo.divide %dw, %n : tensor<3x1xf32>
  %lr = stablehlo.constant dense<0.08> : tensor<3x1xf32>
  %w1, %v1 = func.call @step(%w,%g,%v,%lr) : (tensor<3x1xf32>, tensor<3x1xf32>, tensor<3x1xf32>, tensor<3x1xf32>) -> (tensor<3x1xf32>, tensor<3x1xf32>)
  return %w1, %v1, %loss : tensor<3x1xf32>, tensor<3x1xf32>, tensor<32x1xf32>
}"""
src=here/'demo.mlir';src.write_text('module {\n'+''.join(parts)+driver+'\n}',encoding='utf8')
def dataset(r,n):
    x=r.normal(size=(n,3)).astype('float32');x[:,2]=1
    y=(x@np.array([[1.4],[-.7],[.15]],np.float32)>0).astype('float32')
    return x,y
rng=np.random.default_rng(90210);x,y=dataset(rng,32);xt,yt=dataset(rng,256)
results={}
for backend in ('cpu','vulkan'):
    dev='vulkan' if backend=='vulkan' else 'local-task';kind='vulkan-spirv' if backend=='vulkan' else 'llvm-cpu'
    out=here/('demo-'+backend+'.vmfb');run([compiler,src,'--iree-hal-target-backends='+kind,'-o',out])
    conf=rt.Config(dev);module=rt.load_vm_flatbuffer_file(str(out),driver=dev)
    w=np.zeros((3,1),np.float32);v=w.copy();losses=[]
    for i in range(81):
        wn,vn,loss=module.train(x,y,w,v)
        losses.append(float(host(loss,conf,backend).mean()))
        if i<80:w=wn;v=vn
    w=host(w,conf,backend)
    correct=int(np.sum((xt@w>0)==yt));assert losses[-1]<losses[0]/3 and correct>=225
    results[backend]=dict(loss=losses,weights=w.ravel().tolist(),test_correct=correct,test_total=len(yt))
np.testing.assert_allclose(results['cpu']['weights'],results['vulkan']['weights'],rtol=1e-4,atol=1e-5)
(here/'training.json').write_text(json.dumps(results,indent=2),encoding='utf8')
print([(k,round(v['loss'][0],6),round(v['loss'][-1],6),v['test_correct']) for k,v in results.items()])
