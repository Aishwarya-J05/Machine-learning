import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import plot_tree

hrs=np.array([1,2,3,4,5,6,7,8,10,11,12,13,14,15]).reshape(-1,1)
result=np.array([0,0,1,0,1,1,0,0,1,0,1,0,1,1])
print(hrs)
print(result)

model=DecisionTreeClassifier()
print(model)

model.fit(hrs,result)
print("Model trained successfully")

pred=model.predict([[9]])
print("Predicted result", pred)

plot_tree(model, feature_names=['Study Hours'], class_names=['Fail', 'Pass'], filled=True)
plt.show()