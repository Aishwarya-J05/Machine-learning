# Step 1 - Import Libraries
from xml.parsers.expat import model

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

# Step 2 - Load Dataset
data = pd.read_csv("titanic.csv")

print(data.head())

# Step 3 - Select Features
X = data[['Pclass','Age','Fare']].fillna(data['Age'].mean())
y = data['Survived']

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)

lr_model = LogisticRegression()

lr_model.fit(X_train,y_train)
lr_pred = lr_model.predict(X_test)
print("Accuracy:", lr_model.score(X_test,y_test))

print("Predictions:", lr_pred[:10])

plt.plot(y_test.iloc[:10].values, label="Actual")
plt.plot(lr_pred[:10], label="Predicted")
plt.title("Logistic Regression: Actual vs Predicted")
plt.xlabel("Samples")
plt.ylabel("Survived")
plt.legend()    
plt.show()



svm_model = SVC()

svm_model.fit(X_train,y_train)

svm_pred = svm_model.predict(X_test)
print("Predictions:", svm_pred[:10])
print("Accuracy:", svm_model.score(X_test,y_test))

plt.plot(y_test.iloc[:10].values, label="Actual")
plt.plot(svm_pred[:10], label="Predicted")
plt.title("SVM: Actual vs Predicted")
plt.xlabel("Samples")
plt.ylabel("Survived")
plt.legend()    
plt.show()


dt_model = DecisionTreeClassifier()

dt_model.fit(X_train,y_train)
dt_pred = dt_model.predict(X_test)
print("Predictions:", dt_pred[:10])
print("Accuracy:", dt_model.score(X_test,y_test))

plt.plot(y_test.iloc[:10].values, label="Actual")
plt.plot(dt_pred[:10], label="Predicted")
plt.title("Decision Tree: Actual vs Predicted")
plt.xlabel("Samples")
plt.ylabel("Survived")
plt.legend()    
plt.show()



lr_acc = lr_model.score(X_test, y_test)
svm_acc = svm_model.score(X_test, y_test)
dt_acc = dt_model.score(X_test, y_test)

models = ["Logistic Regression", "SVM", "Decision Tree"]
accuracies = [lr_acc, svm_acc, dt_acc]

plt.bar(models, accuracies)
plt.title("Model Accuracy Comparison")
plt.xlabel("Models")
plt.ylabel("Accuracy")
plt.show()