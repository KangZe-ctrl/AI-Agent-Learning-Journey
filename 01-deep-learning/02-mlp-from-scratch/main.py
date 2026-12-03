import numpy as np

x=np.array([[0.,0.],[0.,1.],[1.,0.],[1.,1.]])
y=np.array([[0.],[1.],[1.],[0.]])
rng=np.random.default_rng(42)
w1=rng.normal(size=(2,8)); b1=np.zeros(8)
w2=rng.normal(size=(8,1)); b2=np.zeros(1)
for epoch in range(4000):
    h=np.tanh(x@w1+b1)
    z=h@w2+b2
    p=1/(1+np.exp(-z))
    loss=np.mean(np.logaddexp(0,z)-y*z)
    dz=(p-y)/len(x)
    dh=(dz@w2.T)*(1-h*h)
    g1=x.T@dh; g2=h.T@dz
    w1-=.1*g1; b1-=.1*dh.sum(0)
    w2-=.1*g2; b2-=.1*dz.sum(0)
    if epoch%1000==0: print(epoch,loss)
p=1/(1+np.exp(-(np.tanh(x@w1+b1)@w2+b2)))
print(p.ravel())
assert np.array_equal(p>.5,y.astype(bool))
