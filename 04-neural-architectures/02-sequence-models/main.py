import torch
from torch import nn

torch.manual_seed(42)
x=torch.randn(128,10,1); y=x[:,0,0]+x[:,-1,0]
for cls in (nn.RNN,nn.LSTM,nn.GRU):
    r=cls(1,16,batch_first=True); head=nn.Linear(16,1)
    opt=torch.optim.Adam(list(r.parameters())+list(head.parameters()),lr=.02)
    for _ in range(80):
        opt.zero_grad(); h,_=r(x[:96]); pred=head(h[:,-1]).squeeze(-1)
        loss=nn.functional.mse_loss(pred,y[:96]); loss.backward(); opt.step()
    with torch.no_grad(): print(cls.__name__,nn.functional.mse_loss(head(r(x[96:])[0][:,-1]).squeeze(-1),y[96:]).item())
