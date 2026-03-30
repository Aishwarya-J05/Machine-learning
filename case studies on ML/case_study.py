import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 


from sklearn.datasets import load_iris


iris = load_iris()
iris

data = pd.DataFrame(iris.data , columns = iris.feature_names)

data["target"] = iris.target

data