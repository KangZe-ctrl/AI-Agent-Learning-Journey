import copy
import torch
from torch import nn

torch.manual_seed(42)
x=torch.randn(200,4); y=x[:,:1]**2+x[:,1:2]
base=nn.Sequential(nn.Linear(4,32),nn.Tanh(),nn.Linear(32,1))
for layer in base:
    if isinstance(layer,nn.Linear): nn.init.xavier_uniform_(layer.weight)
for name in ["sgd","momentum","adam"]:
    m=copy.deepcopy(base)
    opt=torch.optim.Adam(m.parameters(),lr=.02) if name=="adam" else torch.optim.SGD(m.parameters(),lr=.03,momentum=.9 if name=="momentum" else 0)
    for _ in range(150):
        opt.zero_grad(); loss=nn.functional.mse_loss(m(x),y)
        loss.backward(); nn.utils.clip_grad_norm_(m.parameters(),5); opt.step()
    print(name,loss.item())
    assert torch.isfinite(loss)
