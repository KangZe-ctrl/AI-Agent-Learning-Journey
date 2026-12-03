import torch
from torch import nn

torch.manual_seed(42)
x=torch.randn(8,1,16,16)
patch=nn.Conv2d(1,32,kernel_size=4,stride=4)
tokens=patch(x).flatten(2).transpose(1,2)
cls=nn.Parameter(torch.zeros(1,1,32)); pos=nn.Parameter(torch.randn(1,17,32)*.02)
z=torch.cat([cls.expand(len(x),-1,-1),tokens],1)+pos
encoder=nn.TransformerEncoderLayer(32,4,64,batch_first=True,dropout=0.)
logits=nn.Linear(32,3)(encoder(z)[:,0])
assert tokens.shape==(8,16,32) and logits.shape==(8,3)
print("patches",tokens.shape,"logits",logits.shape)
