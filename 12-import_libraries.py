""" numpy,pandas,matplotlib,seaborn,sklearn   import libraries
import numpy as np  # numerical python
import pandas as pd  # data analysis and manipulation       
import matplotlib.pyplot as plt  # data visualization
import seaborn as sns  # statistical data visualization
from sklearn.model_selection import train_test_split  # machine learning model selection
from sklearn.linear_model import LinearRegression  # linear regression model
from sklearn.metrics import mean_squared_error, r2_score  # model evaluation metrics
# Example usage of some imported libraries
# Create a numpy array
array = np.array([1, 2, 3, 4, 5])
print("Numpy Array:", array)    
# Create a pandas DataFrame
data = {'A': [1, 2, 3], 'B': [4, 5, 6]}
df = pd.DataFrame(data)
print("Pandas DataFrame:\n", df)
# Plot a simple graph using matplotlib
plt.plot(array, array**2)
plt.title("Simple Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
# Create a simple seaborn plot
sns.scatterplot(x='A', y='B', data=df)
plt.title("Seaborn Scatter Plot")
plt.show()
# Note: To use these libraries, you need to have them installed in your Python environment. You can install them using pip:
# pip install numpy pandas matplotlib seaborn scikit-learn
# Example of using sklearn for a simple linear regression"""


#if you want to print the value of pi
from math import pi
print("Value of pi:", pi)
# and an other way is
import math
print("Value of pi using math module:", math.pi)

import statistics as stats
data = [1, 2, 3, 4, 5]  # Sample data
mean = stats.mean(data) # Calculate mean    
median = stats.median(data) # Calculate median
mode = stats.mode(data) # Calculate mode
print(f"Mean: {mean}, Median: {median}, Mode: {mode}")