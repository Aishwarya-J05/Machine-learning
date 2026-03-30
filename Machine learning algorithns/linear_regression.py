# Step 1 - Importing Libraries

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Step 2 - Create Dataset - or Upload Dataset
study_hours = np.array([2,4,6,8]).reshape(-1,1)
marks = np.array([30,50,70,90])
print("Study hours of student",study_hours)
print("Marks scored by student:",marks)

# Step 3 - Create or Initialize Model
model = LinearRegression()
print(model)

# Step 4 - Training the model
model.fit(study_hours,marks)


# Step 5 - Predict New values
pred_marks = model.predict([[5]])


# Step 6 - Printing the output
print("Predicted Marks for 5 hours:",pred_marks)


# Step 7 - Visualizing the data
plt.scatter(study_hours,marks,color = "blue")


# Step 8 - Plotting the regression line
plt.plot(study_hours,model.predict(study_hours), color = "red")

plt.title("Linear Regression - Study - Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()