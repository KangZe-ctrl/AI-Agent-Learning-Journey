evidence={"p1":"The experiment uses a synthetic dataset."}
def researcher():
    return list(evidence.items())
def writer(items):
    return [{"source":k,"claim":v} for k,v in items]+[{"source":"p1","claim":"The model is always superior."}]
def verifier(draft):
    return [c for c in draft if c["source"] in evidence and c["claim"] in evidence[c["source"]]]
draft=writer(researcher())
approved=verifier(draft)
assert len(approved)==1
print("Accepted",approved,"Rejected",len(draft)-len(approved))
print("Toy exact-match policy; real semantic support needs review.")
