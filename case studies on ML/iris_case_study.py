import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import accuracy_score
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris=load_iris()
print(iris)

df=pd.DataFrame(iris.data, columns=iris.feature_names)

df['target']=iris.target

print(df.head())

df["target"]=iris.target

x=df.drop("target", axis=1)
y=df["target"]

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2, random_state=42)

model=DecisionTreeClassifier()

model.fit(x_train, y_train)
y_pred=model.predict(x_test)
print("Predictions:", y_pred)

accuracy= accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

new_flower = [[5.1,3.5,1.4,0.2]]

prediction = model.predict(new_flower)

print("Predicted Flower:", iris.target_names[prediction])