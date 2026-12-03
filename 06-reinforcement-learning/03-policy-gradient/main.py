import torch
from torch import nn
torch.manual_seed(42)
actor=nn.Linear(2,2); critic=nn.Linear(2,1)
opt=torch.optim.Adam(list(actor.parameters())+list(critic.parameters()),lr=.02)
for _ in range(100):
    x=torch.randn(128,2); correct=(x[:,0]>0).long()
    dist=torch.distributions.Categorical(logits=actor(x)); a=dist.sample()
    old=dist.log_prob(a).detach(); r=(a==correct).float()
    adv=(r-critic(x).squeeze(1)).detach()
    for _ in range(4):
        ratio=(torch.distributions.Categorical(logits=actor(x)).log_prob(a)-old).exp()
        loss=-torch.minimum(ratio*adv,ratio.clamp(.8,1.2)*adv).mean()+.5*(critic(x).squeeze(1)-r).square().mean()
        opt.zero_grad(); loss.backward(); opt.step()
x=torch.randn(1000,2)
print("policy accuracy",(actor(x).argmax(1)==(x[:,0]>0)).float().mean().item())
