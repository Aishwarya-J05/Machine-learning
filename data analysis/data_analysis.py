import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


arr = np.array([80,40,55,63])
print(arr)

print(type(arr))
print(arr.ndim)


matrix = np.array([[[1,2],[3,4],[3,4]]])
print(matrix)
print(matrix.ndim)

df = pd.read_csv("C:/Users/Asus/Downloads/internship/Glowlogics AI/Student.csv")
print(df)

print(df.describe())
print(df.info())
print(df.head())
print(df.tail())
print(df.columns)
print(df["Name"])
print(df["Marks"].mean())
print(df["Marks"].median())
print(df.isnull().sum())
print(df[df["Marks"] > 75])
print(df[df["City"] == "Banglore"])
df["Passed"] = df["Marks"] > 70
print(df)

df["Name"] = df["Name"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].mean())
plt.bar(df["Name"], df["Marks"])
plt.show()

plt.plot(df["Marks"])
plt.show()
plt.bar(df["Name"],df["Marks"])
plt.show()
plt.hist(df["Marks"])
plt.show()

plt.scatter(df["Age"],df["Marks"])
plt.xlabel("Age of students")
plt.ylabel("Marks of students")
plt.show()

sns.scatterplot(x="Age",y="Marks", data=df)
plt.show()