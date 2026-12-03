import re
from sklearn.feature_extraction.text import TfidfVectorizer

docs={"p1":"Graph convolution aggregates neighboring node features. Contrastive learning aligns representations.","p2":"A causal mask prevents attention to future tokens. The model predicts subsequent tokens."}
chunks=[]
for pid,txt in docs.items():
    for start in range(0,len(txt),60):
        end=min(len(txt),start+80)
        chunks.append((pid,start,end,txt[start:end]))
        if end==len(txt): break
vec=TfidfVectorizer(); mat=vec.fit_transform([c[3] for c in chunks])
scores=(mat@vec.transform(["graph node features"]).T).toarray().ravel()
for i in scores.argsort()[::-1][:2]:
    pid,s,e,quote=chunks[i]; assert docs[pid][s:e]==quote
    print(pid,s,e,quote,float(scores[i]))
