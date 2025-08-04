import numpy as np

# n1 = np.arange(0,36)   # Array + Range create an array from 0 to 35
# print(n1)

# n2 = n1.reshape(6,6)  # Converts array into 2d array
# Possible 2d array : 1,36  36,1  2,18  18,2  3,12  12,3  4,9  9,4  6,6
# print(n2)

# # SLICING USING numpy
#
# index 0  1  2  3  4  5
#  0 [[ 0  1  2  3  4  5]
#  1  [ 6  7  8  9 10 11]
#  2  [12 13 14 15 16 17]
#  3  [18 19 20 21 22 23]
#  4  [24 25 26 27 28 29]
#  5  [30 31 32 33 34 35]]
#
# print(n2[2:5, 2:6])
# print(n2[2:6, 1:3])
# print(n2[:, :])
# print(n2[5, :])
# print(n2[5:, :])
# print(n2[3:, :])
# print(n2[-1:, :])
# print(n2[-2:, :])

# # BROADCASTING USING numpy

# n3 = np.array([[2, 3, 4, 5], [4, 6, 3, 2], [7, 6, 5, 4]])
# k1 = 3
# print(n3*k1)
#
# k2 = [2,3,4,2]
# print(n3*k2)
#
# k3 = [[2], [3], [2]]
# print(n3*k3)

# # Linear Algebra Operations

# a = np.array([[2,3,4], [1,3,4]])
# print(a)
#
# b = np.array([[1,3,2], [2,2,1]])
# print(b)
#
# # print(np.dot(a,b))
# print(np.transpose(b))
# print(np.dot(a,np.transpose(b)))

# To solve a linear algebra
A = np.array([[3,2,1], [2,1,5], [1,1,1]])
# print(A)

X = np.array([['x'], ['y'], ['z']])
# print(X)

B = np.array([[10], [15], [5]])
# print(B)

Ainv = np.linalg.inv(A)
print(Ainv)

X = np.dot(Ainv, B)
print(X)

print(np.dot(A, X))
