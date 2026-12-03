from collections import defaultdict

sources={"p1":"GCN aggregates neighbor features.","p2":"Attention uses a weighted sum of values."}
claims=[("GCN aggregates neighbor features.","p1"),("GCN always improves accuracy.","p1"),("fabricated source","p3")]
graph=defaultdict(set)
for claim,pid in claims:
    found=pid in sources and claim in sources[pid]
    print("EXACT_SOURCE_MATCH" if found else "UNVERIFIED",claim)
    if found: graph[pid].add(claim); graph[claim].add(pid)
assert len(graph["p1"])==1
assert not graph["p3"]
print("Exact match is not a general entailment check.")
