import random, collections, copy
import torch
from torch import nn
random.seed(42); torch.manual_seed(42); torch.set_num_threads(1)
q=nn.Sequential(nn.Linear(5,32),nn.ReLU(),nn.Linear(32,2)); target=copy.deepcopy(q)
opt=torch.optim.Adam(q.parameters(),lr=.01); memory=collections.deque(maxlen=1000)
def one(s): return nn.functional.one_hot(torch.as_tensor(s),5).float()
s=0
for step in range(1200):
    a=random.randrange(2) if random.random()<.3 else int(q(one(s)).argmax())
    n=max(0,min(4,s+2*a-1)); done=n==4
    memory.append((s,a,1. if done else -.02,n,done)); s=0 if done else n
    if len(memory)<32: continue
    states,actions,rewards,nxt,ends=zip(*random.sample(list(memory),32))
    with torch.no_grad(): y=torch.tensor(rewards)+.95*(~torch.tensor(ends))*target(one(nxt)).max(1).values
    pred=q(one(states)).gather(1,torch.tensor(actions)[:,None]).squeeze(1)
    loss=nn.functional.smooth_l1_loss(pred,y)
    opt.zero_grad(); loss.backward(); opt.step()
    if step%50==0: target.load_state_dict(q.state_dict())
print("greedy actions",q(one(range(4))).argmax(1))
