from sklearn.datasets import make_moons
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

x,y=make_moons(n_samples=300,noise=.06,random_state=42)
for m in [KMeans(n_clusters=2,n_init=10,random_state=42),DBSCAN(eps=.2,min_samples=5),AgglomerativeClustering(n_clusters=2)]:
    labels=m.fit_predict(x)
    print(type(m).__name__,"ARI",adjusted_rand_score(y,labels),"NMI",normalized_mutual_info_score(y,labels))
z=PCA(n_components=1).fit_transform(x)
t=TSNE(n_components=2,perplexity=20,random_state=42).fit_transform(x)
assert z.shape==(300,1) and t.shape==(300,2)
print("PCA and t-SNE:",z.shape,t.shape)
