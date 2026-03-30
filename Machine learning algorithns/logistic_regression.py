# Step 1 - Importing the Libraries
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
from sklearn.linear_model import LogisticRegression

print("All Modules installed")

# Step 2 - Creating or Loading the Dataset

hours = np.array([1,2,3,4,5,6,7,8,9]).reshape(-1,1)

result = np.array([0,0,0,0,0,1,1,1,1])

print(hours)
print(result)

# Step - 3 
model = LogisticRegression()


# Training the Model
model.fit(hours,result)

print("Model Trained")


# Step 5

predict = model.predict([[5]])
print("Prediction for 5 hours:", predict)


# Probability Predition

probability = model.predict_proba([[5]])
print("Probability", probability)