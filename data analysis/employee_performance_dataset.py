import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LogisticRegression

#Step 2 - Create Dataset aand loading it
df=pd.read_csv("employee_performance_dataset.csv")

print(df.head())


df.drop(["Employee_ID"], axis=1, inplace=True)
df.drop(["Department"], axis=1, inplace=True)

print(df.info())
print(df.describe())
print(df.isnull().sum())

plt.bar(df["Years_of_Experience"], df["Performance_Score"], color="pink")
plt.title("Years of Experience vs Performance Score")
plt.show()

sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.show()
#Step 3 - Create Model
model=LogisticRegression(max_iter=10)

#Step 4 - Train the model
X=df.drop(["Performance_Score"], axis=1)
y=df["Performance_Score"]
model.fit(X,y)
print("Model trained successfully")


#Step 5 - Prediction
new_employee = pd.DataFrame({
    "Years_of_Experience": [5],
    "Monthly_Salary": [60000],
})

predicted_score = model.predict(new_employee)
print("Predicted Performance Score for the new employee:", predicted_score)

# Step 6 - Visualize the data
# Plot actual data
plt.scatter(X["Years_of_Experience"], y, color="lightblue", label="Actual Data")
# Plot prediction point
plt.scatter(5, predicted_score[0], color="red", s=100, label="New Employee Prediction")

plt.title("Logistic Regression - Years of Experience vs Performance Score")
plt.xlabel("Years of Experience")
plt.ylabel("Performance Score")
plt.legend()
plt.show()