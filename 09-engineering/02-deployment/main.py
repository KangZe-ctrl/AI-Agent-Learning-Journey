import json, os, time, hashlib
from pathlib import Path
config={"model":os.getenv("MODEL_NAME","toy-baseline"),"seed":42}
start=time.perf_counter()
pred=[1,0,1,1]; target=[1,0,0,1]
report={"config":config,"accuracy":sum(a==b for a,b in zip(pred,target))/len(target),"latency_ms":(time.perf_counter()-start)*1000}
report["config_sha256"]=hashlib.sha256(json.dumps(config,sort_keys=True).encode()).hexdigest()
print(json.dumps(report,indent=2))
assert report["accuracy"]==.75
