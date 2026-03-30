import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans

# the income an d spending data of customers
data=np.array([[20,30],
               [22,32],
               [25,28],
               [27,35],
               [80,70],
               [85,75],
               [88,72],
               [90,78]])

kmeans=KMeans(n_clusters=2)
print(kmeans)

kmeans.fit(data)
print("Model trained successfully")

labels=kmeans.labels_
print("Cluster labels:", labels)    

plt.scatter(data[:,0], data[:,1], c=labels)
plt.title("K-Means Clustering")
plt.xlabel("Income")
plt.ylabel("Spending")
plt.show()