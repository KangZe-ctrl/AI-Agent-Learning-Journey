import numpy as np

rng=np.random.default_rng(42)
q,k,v=[rng.normal(size=(5,4)) for _ in range(3)]
def softmax(x):
    z=np.exp(x-x.max(axis=-1,keepdims=True)); return z/z.sum(axis=-1,keepdims=True)
scores=q@k.T/2
full=softmax(np.where(np.tril(np.ones((5,5),bool)),scores,-np.inf))@v
cached=np.vstack([softmax(q[i]@k[:i+1].T/2)@v[:i+1] for i in range(5)])
np.testing.assert_allclose(full,cached)
def rope(x):
    ang=np.arange(len(x))[:,None]/10000**(np.arange(0,x.shape[1],2)/x.shape[1])
    a,b=x[:,::2],x[:,1::2]
    y=np.empty_like(x); y[:,::2]=a*np.cos(ang)-b*np.sin(ang); y[:,1::2]=a*np.sin(ang)+b*np.cos(ang)
    return y
np.testing.assert_allclose(np.linalg.norm(rope(q),axis=1),np.linalg.norm(q,axis=1))
logits=np.array([3.,2.,1.,0.])
for temp in (.5,1.,2.):
    p=softmax(logits/temp); order=np.argsort(-p)
    keep=order[np.cumsum(p[order])-p[order]<.9][:3]
    print(temp,keep,(p[keep]/p[keep].sum()).round(3))
w=rng.normal(size=(16,16)); scale=np.abs(w).max()/127
print("int8 max error",np.max(np.abs(w-np.round(w/scale).astype(np.int8)*scale)))
