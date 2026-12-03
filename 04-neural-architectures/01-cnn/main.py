import torch
from torch import nn

torch.manual_seed(42)
x=torch.randn(128,1,16,16)*.2; y=torch.arange(128)%2
x[y==0,:,4:6,:]+=1
x[y==1,:,:,4:6]+=1
m=nn.Sequential(nn.Conv2d(1,8,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),nn.Flatten(),nn.Linear(8*8*8,2))
opt=torch.optim.Adam(m.parameters(),lr=.01)
for _ in range(40):
    opt.zero_grad(); loss=nn.functional.cross_entropy(m(x[:96]),y[:96]); loss.backward(); opt.step()
print("test accuracy",(m(x[96:]).argmax(1)==y[96:]).float().mean().item())
assert m(x[:2]).shape==(2,2)
