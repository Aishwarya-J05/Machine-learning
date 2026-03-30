import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

print("All Modules installed")

Exam_Score = np.array([[67],[61],[74],[71],[70],[71],[67],[66],[69]]).reshape(-1,1)
School_Type = np.array([0,0,0,0,0,0,1,0,1])

print(Exam_Score)
print(School_Type)

model = LogisticRegression()

model.fit(Exam_Score,School_Type)

print("Modal Trained")

predict = model.predict([[70]])
print("Predict for 70 Exam score:", predict)

probability = model.predict_proba([[70]])
print("Probability",probability)

plt.plot(Exam_Score,model.predict(School_Type),color = "red")
plt.title("Logistic Regression - Exam Score - School Type")

plt.xlabel("Exam Scores")
plt.ylabel("School Type")
plt.show()

