import torch
from torch import nn
torch.manual_seed(42)
torch.set_num_threads(1)
g=nn.Sequential(nn.Linear(2,32),nn.ReLU(),nn.Linear(32,2))
d=nn.Sequential(nn.Linear(2,32),nn.ReLU(),nn.Linear(32,1))
og=torch.optim.Adam(g.parameters(),lr=.003); od=torch.optim.Adam(d.parameters(),lr=.003)
def sample(n):
    return torch.randn(n,2)*.25+torch.tensor([[1.,1.],[-1.,-1.]])[torch.randint(2,(n,))]
for _ in range(250):
    real=sample(64); fake=g(torch.randn(64,2))
    dl=nn.functional.softplus(-d(real)).mean()+nn.functional.softplus(d(fake.detach())).mean()
    od.zero_grad(); dl.backward(); od.step()
    gl=nn.functional.softplus(-d(fake)).mean()
    og.zero_grad(); gl.backward(); og.step()
print("GAN",dl.item(),gl.item())
steps=30; beta=torch.linspace(.001,.1,steps); alpha=1-beta; ab=alpha.cumprod(0)
net=nn.Sequential(nn.Linear(3,64),nn.SiLU(),nn.Linear(64,2))
opt=torch.optim.Adam(net.parameters(),lr=.003)
for _ in range(500):
    x=sample(64); t=torch.randint(steps,(64,)); noise=torch.randn_like(x)
    xt=ab[t,None].sqrt()*x+(1-ab[t,None]).sqrt()*noise
    pred=net(torch.cat([xt,t[:,None]/steps],1))
    loss=(pred-noise).square().mean()
    opt.zero_grad(); loss.backward(); opt.step()
with torch.no_grad():
    z=torch.randn(16,2)
    for t in reversed(range(steps)):
        pred=net(torch.cat([z,torch.full((16,1),t/steps)],1))
        z=(z-beta[t]/(1-ab[t]).sqrt()*pred)/alpha[t].sqrt()
        if t>0: z+=((beta[t]*(1-ab[t-1])/(1-ab[t])).sqrt())*torch.randn_like(z)
print("DDPM noise loss",loss.item(),"samples",z[:3])
