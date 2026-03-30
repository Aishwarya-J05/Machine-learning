# STEP 1 - Import Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# STEP 2 - Load Dataset
data = pd.read_csv("amazon_sales_dataset.csv")

print("\nDataset Shape:", data.shape)
print("\nFirst 5 Rows:\n", data.head())

# STEP 3 - Data Preprocessing
data = pd.get_dummies(data,
                      columns=["product_category","customer_region","payment_method"],
                      drop_first=True)


X = data[['price','discount_percent','quantity_sold','rating','review_count']]
y = data['total_revenue']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

revenue_pred = lr_model.predict(X_test)

print("Sample Revenue Predictions:\n", revenue_pred[:10])

plt.plot(y_test.iloc[:10].values, label="Actual Revenue")
plt.plot(revenue_pred[:10], label="Predicted Revenue")
plt.title("Linear Regression: Actual vs Predicted")
plt.xlabel("Samples")
plt.ylabel("Revenue")
plt.legend()
plt.show()

