import torch
from torch import nn
import numpy as np
torch.manual_seed(42)
latent=torch.randn(64,4); x=latent@torch.randn(4,8); y=latent@torch.randn(4,6)
a=nn.Linear(8,16); b=nn.Linear(6,16)
opt=torch.optim.Adam(list(a.parameters())+list(b.parameters()),lr=.02)
labels=torch.arange(len(x))
for _ in range(200):
    z=nn.functional.normalize(a(x),dim=-1)@nn.functional.normalize(b(y),dim=-1).T/.1
    loss=(nn.functional.cross_entropy(z,labels)+nn.functional.cross_entropy(z.T,labels))/2
    opt.zero_grad(); loss.backward(); opt.step()
print("paired training retrieval",(z.argmax(1)==labels).float().mean().item())
fs=8000; t=np.arange(fs)/fs; signal=np.sin(2*np.pi*440*t)
f=np.fft.rfftfreq(fs,1/fs)[np.abs(np.fft.rfft(signal)).argmax()]
assert f==440
print("dominant frequency",f)
