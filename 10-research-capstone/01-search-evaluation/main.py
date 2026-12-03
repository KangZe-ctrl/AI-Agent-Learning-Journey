def metrics(ranking,relevant,k=3):
    top=list(dict.fromkeys(ranking))[:k]
    hits=[x in relevant for x in top]
    return {"precision":sum(hits)/k,"recall":sum(hits)/len(relevant),"rr":next((1/i for i,h in enumerate(hits,1) if h),0.)}
truth={"p1","p3","p5"}
for rank in [["p2","p1","p3","p5"],["p1","p3","p5","p2"]]:
    print(metrics(rank,truth))
assert metrics(["p1","p3","p5"],truth)["recall"]==1
