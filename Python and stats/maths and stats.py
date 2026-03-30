import numpy as np
from scipy import stats
import random
import matplotlib.pyplot as plt


a=[2,6,7] # Vector
print(a)

b=[[2,4,6],
 [5,8,6],
 [7,9,0]]
print(type(b))


vector = np.array([10,20,30])
print("Vectors:",vector)


matrix = np.array([[1,2],
                   [3,4]])
print("Matrix:\n", matrix)
print(matrix.shape)



mat_mul = np.dot(matrix,matrix)
print("Matrix multiplication result:\n", mat_mul)


marks = [30,35,40,28,30]
np.mean(marks)
print("Mean of Marks:" ,np.mean(marks))

print("Median of Marks:" ,np.median(marks))

print("Mode of Marks:" ,stats.mode(marks))

print("Variance:", np.var(marks))

print("Standard Deviation:", np.std(marks))


for i in range(10):
  toss = random.choice(["Heads", "Tails"])
  print(toss)



rolls = []
for i in range(100):
  rolls.append(random.randint(1,6))
mean = sum(rolls) / len(rolls)

print("Average of Die rolls", mean)


heights = np.random.normal(170 , 10, 100)

plt.hist(heights,bins = 30),
plt.show()

plt.hist(heights),
plt.show()
