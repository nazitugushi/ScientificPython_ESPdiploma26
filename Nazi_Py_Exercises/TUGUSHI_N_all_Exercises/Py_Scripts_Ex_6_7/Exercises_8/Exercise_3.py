import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

matrix = np.random.rand(5,5) # create a random matrix with numpy
print(matrix)
np.savetxt("matrix_data.txt", matrix) # Save the matrix data 

upload_matrix = np.loadtxt('matrix_data.txt')# read it back with numpy
print(upload_matrix) 

# Statistics with Numpy

print('sum:',np.sum(matrix))
print('product:',np.prod(matrix))
print('mean:',np.mean(matrix))
print('standard deviation:',np.std(matrix))
print('variance:',np.var(matrix))
print('minimum:',np.min(matrix))
print('maximum:',np.max(matrix))
print('median:',np.median(matrix))
print('index of min:',np.argmin(matrix))
print('index of max:',np.argmax(matrix))

# read the same file with pandas
upload_matrix = pd.read_csv("matrix_data.txt", sep='\\s+', header=None) # Read the txt file using read_csv in pandas
print(upload_matrix)

# Calculate the same Statistics using Pandas
matrix_max = upload_matrix.max()
print(matrix_max)
matrix_sum = upload_matrix.sum()
print(matrix_sum)
matrix_mean = upload_matrix.mean()
print(matrix_mean)
matrix_median = upload_matrix.median()
print(matrix_median)
statistics = upload_matrix.describe()
print(statistics)
