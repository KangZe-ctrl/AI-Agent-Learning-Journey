import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize

docs=["graph neural networks aggregate nodes","contrastive learning aligns graph views","language models predict tokens","citation evidence supports claims","graph clustering groups similar nodes"]
vec=TfidfVectorizer(); x=vec.fit_transform(docs); q=vec.transform(["graph clustering"])
sparse=(x@q.T).toarray().ravel()
svd=TruncatedSVD(n_components=3,random_state=42).fit(x)
dense=(normalize(svd.transform(x))@normalize(svd.transform(q)).T).ravel()
score=np.zeros(len(docs))
for scores in (sparse,dense):
    for rank,i in enumerate(np.argsort(-scores,kind="stable"),1): score[i]+=1/(60+rank)
rank=np.argsort(-score); print([(docs[i],round(score[i],4)) for i in rank])
print("recall@3",len(set(rank[:3])&{0,4})/2)
