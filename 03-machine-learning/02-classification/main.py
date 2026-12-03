from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, AdaBoostClassifier
from sklearn.metrics import f1_score, roc_auc_score, confusion_matrix

x, y = load_breast_cancer(return_X_y=True)
a,b,c,d = train_test_split(x,y,test_size=.25,stratify=y,random_state=42)
models = [LogisticRegression(max_iter=2000), KNeighborsClassifier(), SVC(probability=True,random_state=42), DecisionTreeClassifier(random_state=42), RandomForestClassifier(n_estimators=50,random_state=42), GradientBoostingClassifier(random_state=42), AdaBoostClassifier(random_state=42)]
for m in models:
    p = make_pipeline(StandardScaler(),m).fit(a,c)
    pred = p.predict(b)
    print(type(m).__name__, "F1",round(f1_score(d,pred),3),"AUC",round(roc_auc_score(d,p.predict_proba(b)[:,1]),3), confusion_matrix(d,pred).tolist())
