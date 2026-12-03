import torch
from torch import nn

torch.manual_seed(42)
e=nn.Embedding(20,16)
source=torch.randint(20,(2,5)); target=torch.randint(20,(2,4))
enc=nn.TransformerEncoderLayer(16,4,32,batch_first=True,dropout=0.)
h=enc(e(source)); head=nn.Linear(16,20)
print("masked-token logits shape",head(h[:,2]).shape)
decoder=nn.TransformerDecoderLayer(16,4,32,batch_first=True,dropout=0.)
mask=torch.triu(torch.ones(4,4,dtype=torch.bool),1)
out=decoder(e(target),h,tgt_mask=mask)
assert out.shape==(2,4,16)
print("cross-attended target",out.shape)
