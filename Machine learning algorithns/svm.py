import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn import svm

hrs=np.array([1,2,3,4,5,6,7,8]).reshape(-1,1)
result=np.array([0,0,0,0,1,1,1,1])
print(hrs)

model=svm.SVC(kernel='linear')

model.fit(hrs,result)
print("Model trained successfully")

pred=model.predict([[9]])
print("Predicted result", pred)

plt.title("Hours vs Result")
plt.xlabel("Hours") 
plt.ylabel("Result")
sns.scatterplot(x=hrs.flatten(), y=result)
sns.scatterplot(x=9, y=pred, color='red', label='Predicted Point')
# plt.show()

w=model.coef_[0]
b=model.intercept_[0]


x=np.linspace(0,8,100)
y=-b/w[0]
plt.axvline(x=y, color='blue', label='Decision Boundary')
plt.show()