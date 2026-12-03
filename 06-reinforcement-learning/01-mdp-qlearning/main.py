import numpy as np
rng=np.random.default_rng(42)
for method in ("Q-learning","SARSA"):
    q=np.zeros((5,2))
    def act(s):
        return int(rng.integers(2)) if rng.random()<.2 else int(q[s].argmax())
    for ep in range(500):
        s=0; a=act(s)
        for _ in range(40):
            n=int(np.clip(s+(-1 if a==0 else 1),0,4))
            r=1 if n==4 else -.02; next_a=act(n)
            target=r if n==4 else r+.95*(q[n].max() if method=="Q-learning" else q[n,next_a])
            q[s,a]+=.2*(target-q[s,a])
            s=n; a=next_a
            if n==4: break
    print(method,q.round(2),q[:4].argmax(1))
    assert q[0].argmax()==1
