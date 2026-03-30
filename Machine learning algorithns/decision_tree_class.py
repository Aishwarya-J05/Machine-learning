# Step 1
import numpy as np 
import matplotlib.pyplot as plt 
import pandas as pd 
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import plot_tree 

# Create the Dataset

hours = np.array([1,2,3,4,5,6,7,8]).reshape(-1,1)
result = np.array([0,0,0,0,1,1,1,1])
print(hours)
print(result)

# Step 3
model = DecisionTreeClassifier()
print(model)

# Step 4
model.fit(hours,result)

prediction = model.predict([[5]])

print("Prediction for 5 hours:", prediction)


plot_tree(model,feature_names = ["Study Hours"], class_names = ["Fail", "Pass"], filled = True)
plt.show()