import numpy as np

def inputs(spec,rows,cols,seed):
    rng=np.random.default_rng(seed)
    vals={}
    constants={'lr':.012,'decay':.1,'correction1':.19,'correction2':.001999,'tau':.8,'alpha':.3,'bound':1.5,'factor':.2,'count1':3,'count2':7,'threshold':.4,'strength':2.,'radius':.2,'beta':.1}
    for name in spec['inputs']:
        v=rng.normal(size=(rows,cols))
        if name in constants: v.fill(constants[name])
        if name in ('variance','update_energy','accumulator','previous_max'):v=np.abs(v)
        if name=='target':
            if spec['slug'] in ('dice-fit','brier-fit','logistic-loss'): v=(v>0)
            if spec['slug']=='listwise-fit': v=np.abs(v)/np.sum(np.abs(v),axis=1,keepdims=True)
            if spec['slug']=='poisson-fit':v=np.floor(np.abs(v)*3)
        if name=='prediction':v=1/(1+np.exp(-v))
        if name=='label':v=np.where(v<0,-1.,1.)
        if name=='mask':
            v=v>0;v[0]=False
        vals[name]=np.ascontiguousarray(v,dtype=np.float32)
    if 'sine' in vals:
        ang=vals['sine'];vals['sine']=np.sin(ang);vals['cosine']=np.cos(ang)
    if spec['slug'] in ('affine-quantize','int8-roundtrip'): vals['x'][0]=0
    if spec['slug'] in ('logistic-loss','logsoftmax-backward','listwise-fit') and cols>2:
        vals['x'][-1,:2]=[75,-75]
    return vals
