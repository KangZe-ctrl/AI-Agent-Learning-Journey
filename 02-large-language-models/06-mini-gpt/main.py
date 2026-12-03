import torch
from torch import nn

torch.manual_seed(42); torch.set_num_threads(1)
text=("the cat eats fish. the dog eats meat. ")*50
v=sorted(set(text)); ids={c:i for i,c in enumerate(v)}
data=torch.tensor([ids[c] for c in text]); context=16
class GPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.e=nn.Embedding(len(v),32); self.pos=nn.Embedding(context,32)
        self.block=nn.TransformerEncoderLayer(32,4,64,batch_first=True,norm_first=True,dropout=0.)
        self.norm=nn.LayerNorm(32); self.head=nn.Linear(32,len(v))
    def forward(self,t):
        n=t.size(1)
        x=self.e(t)+self.pos(torch.arange(n,device=t.device))
        mask=torch.triu(torch.ones(n,n,dtype=torch.bool,device=t.device),1)
        return self.head(self.norm(self.block(x,src_mask=mask)))
m=GPT(); opt=torch.optim.AdamW(m.parameters(),lr=.005)
for step in range(180):
    starts=torch.randint(len(data)-context,(16,))
    seq=data[starts[:,None]+torch.arange(context+1)]
    logits=m(seq[:,:-1]); loss=nn.functional.cross_entropy(logits.reshape(-1,len(v)),seq[:,1:].reshape(-1))
    opt.zero_grad(); loss.backward(); opt.step()
    if step in (0,179): print("step",step,"loss",loss.item())
m.eval(); t=torch.tensor([[ids[c] for c in "the "]])
with torch.no_grad():
    for _ in range(60):
        p=torch.softmax(m(t[:,-context:])[:,-1]/.8,dim=-1)
        t=torch.cat([t,torch.multinomial(p,1)],dim=1)
print("".join(v[i] for i in t[0].tolist()))
