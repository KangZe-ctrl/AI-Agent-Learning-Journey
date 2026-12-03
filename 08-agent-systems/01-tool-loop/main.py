import json
from dataclasses import dataclass
@dataclass
class Call:
    name:str
    args:dict
papers={"p1":"Graph learning uses node neighborhoods.","p2":"Language models predict tokens."}
def search(query):
    return [k for k,v in papers.items() if query.lower() in v.lower()]
def read(paper_id):
    return papers[paper_id]
tools={"search":search,"read":read}
def run(goal,max_steps=3):
    calls=[Call("search",{"query":goal})]
    history=[]
    for _ in range(max_steps):
        if not calls: break
        c=calls.pop(0)
        if c.name not in tools: raise ValueError("unknown tool")
        result=tools[c.name](**c.args)
        history.append({"tool":c.name,"result":result})
        if c.name=="search": calls.extend(Call("read",{"paper_id":pid}) for pid in result)
    return history
print(json.dumps(run("graph"),indent=2))
assert run("graph")[-1]["tool"]=="read"
