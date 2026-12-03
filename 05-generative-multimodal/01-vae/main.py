import torch
from torch import nn
torch.manual_seed(42)
x=torch.randn(256,2)*.2+torch.tensor([[1.,1.],[-1.,-1.]])[torch.arange(256)%2]
enc=nn.Sequential(nn.Linear(2,16),nn.Tanh())
mu=nn.Linear(16,2); logvar=nn.Linear(16,2)
dec=nn.Sequential(nn.Linear(2,16),nn.Tanh(),nn.Linear(16,2))
params=list(enc.parameters())+list(mu.parameters())+list(logvar.parameters())+list(dec.parameters())
opt=torch.optim.Adam(params,lr=.01)
for _ in range(200):
    h=enc(x); m=mu(h); lv=logvar(h).clamp(-8,8)
    z=m+torch.exp(.5*lv)*torch.randn_like(m)
    recon=(dec(z)-x).square().mean()
    kl=-.5*(1+lv-m.square()-lv.exp()).mean()
    loss=recon+.1*kl
    opt.zero_grad(); loss.backward(); opt.step()
print("reconstruction",recon.item(),"KL",kl.item(),"sample",dec(torch.randn(3,2)).detach())
