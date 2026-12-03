import copy
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(42)
x=torch.randn(400,10); y=(x[:,0]+x[:,1]>.0).long()
train=DataLoader(TensorDataset(x[:240],y[:240]),batch_size=32,shuffle=True)
m=nn.Sequential(nn.Linear(10,32),nn.BatchNorm1d(32),nn.ReLU(),nn.Dropout(.2),nn.Linear(32,2))
opt=torch.optim.AdamW(m.parameters(),lr=.01,weight_decay=.01)
best=float("inf"); state=None; stale=0
for epoch in range(50):
    m.train()
    for a,b in train:
        opt.zero_grad(); loss=nn.functional.cross_entropy(m(a),b); loss.backward(); opt.step()
    m.eval()
    with torch.no_grad(): val=nn.functional.cross_entropy(m(x[240:320]),y[240:320]).item()
    if val<best: best=val; state=copy.deepcopy(m.state_dict()); stale=0
    else: stale+=1
    if stale>=6: break
m.load_state_dict(state); m.eval()
with torch.no_grad(): print("held-out accuracy",(m(x[320:]).argmax(1)==y[320:]).float().mean().item())
