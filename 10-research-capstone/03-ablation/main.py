import numpy as np
seeds=[1,2,3,4,5,6,7,8,9,10]
baseline=[]; variant=[]
for seed in seeds:
    rng=np.random.default_rng(seed)
    common=rng.normal(0,.02)
    baseline.append(.7+common)
    variant.append(.72+common+rng.normal(0,.01))
delta=np.array(variant)-baseline
print("SYNTHETIC demonstration only")
print("mean paired improvement",delta.mean(),"standard error",delta.std(ddof=1)/len(delta)**.5)
