# Step 1

import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
from sklearn import svm 

# Step 2

hours = np.array([1,2,3,4,5,6,7,8]).reshape(-1,1)

result = np.array([0,0,1,1,1,1,1,1])

# Step -3 Define the Model 

model = svm.SVC(kernel ="linear")

# Train the model
model.fit(hours,result)


# Step-6 Prediction

prediction = model.predict([[5]])

print("Prediction for 5 study hours:",prediction)


#Step 7 Visualizing the SVM

plt.scatter(hours,result)
# Boundary line

w = model.coef_[0]
b = model.intercept_[0]


x = np.linspace(1,8,100)
y = -(w[0]*x +b) / w[0]

plt.plot(x,y)
plt.show()
