import pandas as pd
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_score, train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import recall_score
d=pd.read_csv('historial_clinico.csv');y=d.fallecimiento
for drop in ([],['tension','fumador'],['tension','fumador','seguimiento']):
    X=d.drop(columns=['fallecimiento']+drop);a,b,c,e=train_test_split(X,y,test_size=.2,stratify=y,random_state=1)
    cv=StratifiedKFold(5,shuffle=True,random_state=1);print('drop',drop)
    for n,m in dict(log=LogisticRegression(max_iter=1000),lda=LinearDiscriminantAnalysis(),qda=QuadraticDiscriminantAnalysis(),svc=SVC(),tree=DecisionTreeClassifier(max_depth=3,min_samples_split=20,min_samples_leaf=10,random_state=1)).items():
        if n=='svc': m=GridSearchCV(make_pipeline(StandardScaler(),m),{'svc__C':[.1,1,10],'svc__kernel':['linear','rbf','poly']},cv=cv).fit(a,c).best_estimator_
        elif n!='tree': m=make_pipeline(StandardScaler(),m)
        s=cross_val_score(m,a,c,cv=cv).mean();m.fit(a,c);p=m.predict(b);print(n,round(s,3),round((p==e).mean(),3),'rec',round(recall_score(e,p),2))
