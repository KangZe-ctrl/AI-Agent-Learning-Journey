import torch
from torch import nn

torch.manual_seed(42)
sentences=["cat eats fish","dog eats meat","cat likes fish","dog likes meat","computer runs code"]*20
v=sorted(set(" ".join(sentences).split())); ids={s:i for i,s in enumerate(v)}
pairs=[]
for s in sentences:
    t=[ids[w] for w in s.split()]
    for i,j in enumerate(t):
        for k in range(max(0,i-1),min(len(t),i+2)):
            if k!=i: pairs.append((j,t[k]))
p=torch.tensor(pairs); e=nn.Embedding(len(v),8); o=nn.Embedding(len(v),8)
opt=torch.optim.Adam(list(e.parameters())+list(o.parameters()),lr=.03)
for _ in range(150):
    negative=torch.randint(len(v),(len(p),4))
    a=e(p[:,0]); positive=(a*o(p[:,1])).sum(-1)
    neg=(a[:,None,:]*o(negative)).sum(-1)
    loss=-nn.functional.logsigmoid(positive).mean()-nn.functional.logsigmoid(-neg).mean()
    opt.zero_grad(); loss.backward(); opt.step()
print("loss",loss.item(),"cat/dog cosine",nn.functional.cosine_similarity(e.weight[ids["cat"]],e.weight[ids["dog"]],dim=0).item())
