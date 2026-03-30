import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

#Step 2 - Create Dataset aand loading it
study_hrs=np.array([1,2,3,4,5,6,7,8,9]).reshape(-1,1)
result=np.array([0,0,0,0,0,1,1,1,1])

print("Study hours:",study_hrs)
print("Result:",result)

#Step 3 - Create Model
model=LogisticRegression()

#Step 4 - Train the model
model.fit(study_hrs,result)

print("Model trained successfully")

#Step 5 - Predict for 5 hours
pred_result=model.predict([[5.9]])

print("Predicted result", pred_result)

# Probability prediction
pred_prob=model.predict_proba([[5.9]])
print("Predicted probability", pred_prob)


# Step 6 - Visualize the data
plt.scatter(study_hrs, result, color="blue")
plt.plot(study_hrs, model.predict(study_hrs), color="red")
plt.title("Logistic Regression - Study vs Result")
plt.xlabel("Study Hours")
plt.ylabel("Result (0 or 1)")
plt.show()

plt.title("Logistic Regression - Study vs Result")
plt.xlabel("Study Hours")
plt.ylabel("Predicted Result")
plt.scatter(5.9, pred_result[0], color="blue")
plt.axvline(x=5.9, color="green", linestyle="--")
plt.axhline(y=pred_result[0], color="green", linestyle="--")
plt.show()

plt.title("Logistic Regression - Study vs Result")
plt.xlabel("Predicted Probability of Result")
plt.ylabel("Predicted Result")
plt.bar(range(len(pred_prob[0])), pred_prob[0], color="pink")
plt.show()