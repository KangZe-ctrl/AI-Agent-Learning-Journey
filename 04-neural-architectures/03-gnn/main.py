import torch
from torch import nn

torch.manual_seed(42)
a=torch.tensor([[1.,1,0,0],[1,1,1,0],[0,1,1,1],[0,0,1,1]])
x=torch.randn(4,3)
d=a.sum(1).rsqrt()
normalized=d[:,None]*a*d[None,:]
w=nn.Linear(3,4,bias=False)
gcn=torch.relu(normalized@w(x))
sage=nn.Linear(6,4)(torch.cat([x,a@x/a.sum(1,keepdim=True)],1))
h=w(x)
q=nn.Linear(4,2,bias=False)(h); k=nn.Linear(4,2,bias=False)(h)
weights=torch.softmax((q@k.T/2**.5).masked_fill(a==0,float("-inf")),dim=-1)
gat=weights@h
for name,z in [("GCN",gcn),("SAGE-like",sage),("attention-based GNN",gat)]: print(name,z.shape,z.detach().numpy().round(3))
assert torch.all(weights[a==0]==0)
