from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
def run(seed=42):
 x,_=make_blobs(n_samples=300,centers=3,n_features=5,cluster_std=.7,random_state=seed)
 p=PCA(n_components=2);z=p.fit_transform(StandardScaler().fit_transform(x))
 y=KMeans(n_clusters=3,n_init=10,random_state=seed).fit_predict(z)
 return {"shape":list(z.shape),"clusters":len(set(y)),"variance":float(p.explained_variance_ratio_.sum()),"silhouette":float(silhouette_score(z,y))}
