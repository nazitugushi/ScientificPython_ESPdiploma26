import numpy as np

class MyMatrix:
    def __init__(self, N):
        self.matrix = np.random.rand(N,N)
        return 

    def inverse(self): 
        return np.linalg.inv(self.matrix)

    def determinant(self): 
        return np.linalg.det(self.matrix)

    def eigenvalues(self):
        return np.linalg.eigvals(self.matrix)

    def __add__(self, operation): 
        return self.matrix + operation.matrix

    def __mul__(self, operator):
        return self.matrix * operator.matrix

N = 4

matrix1 = MyMatrix(N)
matrix2 = MyMatrix(N)

print(matrix1.matrix)
print(matrix1.inverse())
print(matrix2.matrix)
print(matrix2.inverse())
print(matrix1.determinant())
print(matrix1.eigenvalues())
print(matrix1 + matrix2)
print(matrix1 * matrix2)



