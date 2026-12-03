import torch
from torch import nn

torch.manual_seed(42)
base=nn.Linear(16,10); base.requires_grad_(False)
a=nn.Linear(16,2,bias=False); b=nn.Linear(2,10,bias=False)
nn.init.zeros_(b.weight)
x=torch.randn(20,16); y=torch.arange(20)%10
opt=torch.optim.Adam(list(a.parameters())+list(b.parameters()),lr=.03)
for _ in range(80):
    logits=base(x)+b(a(x))
    loss=nn.functional.cross_entropy(logits,y)
    opt.zero_grad(); loss.backward(); opt.step()
assert base.weight.grad is None
print("LoRA params",sum(p.numel() for p in list(a.parameters())+list(b.parameters())),"loss",loss.item())
policy_delta=torch.tensor([1.2,-.4]); ref_delta=torch.tensor([.2,.1])
print("DPO toy loss",(-nn.functional.logsigmoid(.1*(policy_delta-ref_delta))).mean().item())
