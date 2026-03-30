# Step 1 - Import Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Step 2 - Create Dataset
study_hours = np.array([2, 4, 6, 8,10,12]).reshape(-1, 1)
marks = np.array([30, 50, 70, 90, 95, 100])

print("Study hours of student:", study_hours)
print("Marks scored by student:", marks)

# Step 3 - Create Model
model = LinearRegression()

# Step 4 - Train the model
model.fit(study_hours, marks)

# Step 5 - Predict for 5 hours
pred_marks = model.predict([[7]])

print("Predicted Marks for 5 hours:", pred_marks)

# Step 6 - Visualize the data
plt.scatter(study_hours, marks, color="blue")
plt.plot(study_hours, model.predict(study_hours), color="red")
plt.title("Linear Regression - Study vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

plt.title("Linear Regression - Study vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Predicted Marks")
plt.scatter(7, pred_marks, color="blue")
plt.axvline(x=7, color="green", linestyle="--")
plt.axhline(y=pred_marks, color="green", linestyle="--")
plt.show()