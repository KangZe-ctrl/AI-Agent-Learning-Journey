import torch
from torch import nn

torch.manual_seed(42)
x=torch.randn(200,3)
y=x@torch.tensor([[2.],[-1.],[.5]])+.3
w=torch.tensor(2.,requires_grad=True)
(w**2+3*w).backward()
assert w.grad.item()==7
m=nn.Sequential(nn.Linear(3,16),nn.ReLU(),nn.Linear(16,1))
opt=torch.optim.Adam(m.parameters(),lr=.02)
for _ in range(250):
    opt.zero_grad()
    loss=nn.functional.mse_loss(m(x),y)
    loss.backward(); opt.step()
print("MSE",loss.item())
assert loss.item()<.05
