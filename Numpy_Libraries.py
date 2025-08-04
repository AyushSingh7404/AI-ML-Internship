# l1 = [3,4,5,6,7,2]
# print(l1 * 2)

import numpy as np
n1 = np.array([3,4,5,6,7,2])
print(n1 * 2)

# l2 = [2,3,4,5,6] , [ 4,6,3,2,1] , [7,6,5,4,3]
# print(l2)
#
# n2 = np.array([[2, 3, 4, 5, 6], [4, 6, 3, 2, 1], [7, 6, 5, 4, 3]])
# print(n2)
#
# print(np.sum(n2))
# print(np.mean(n2))
# print(np.median(n2))
# print(np.std(n2))
# print(np.var(n2))
# print(np.min(n2))
# print(np.max(n2))
# print(np.argmin(n2))
# print(np.argmax(n2))

# # Calculations are performed for each row if we use axis = 1

# print(np.sum(n2, axis=1))
# print(np.mean(n2, axis=1))
# print(np.median(n2, axis=1))
# print(np.std(n2, axis=1))
# print(np.var(n2, axis=1))
# print(np.min(n2, axis=1))
# print(np.max(n2, axis=1))
# print(np.argmin(n2, axis=1))
# print(np.argmax(n2, axis=1))

# # Calculations are performed for each column if we use axis = 0

# print(np.sum(n2, axis=0))
# print(np.mean(n2, axis=0))
# print(np.median(n2, axis=0))
# print(np.std(n2, axis=0))
# print(np.var(n2, axis=0))
# print(np.min(n2, axis=0))
# print(np.max(n2, axis=0))
# print(np.argmin(n2, axis=0))
# print(np.argmax(n2, axis=0))

# # Hence this was a 2D array thus axis = 2 is meaningless

# print(n2.shape)       # Shows the rows and columns
# print(n2.ndim)        # Shows the dimensions
# print(n2.size)        # Shows the size

# n3 = np.array([[[1, 2, 3, 4], [5, 4, 6, 6], [2, 6, 5, 4]],
#               [[1, 2, 3, 4], [5, 4, 6, 6], [2, 6, 5, 4]]])
# print(n3)
# # print(n3.ndim)
# # print(n3.size)
#
# print(np.sum(n3, axis=0))  # Add row wise by summing the two floors
#
# print(np.sum(n3, axis=1))  # Add column wise of each floor
#
# print(np.sum(n3, axis=2))  # Add row wise of one floor

# print(np.zeros((3,4)))

# print(np.ones((3,4)))

# print(np.eye(4))

# print(np.random.randint(0,10))

# print(np.random.randint(0,10,(3,4)))

# n5 = np.random.randint(0,10,(3,4))
# print(n5)
#
# n6 = np.random.randint(0,10,(2,4))
# print(n6)
#
# n7 = np.random.randint(0,10,(2,2))
# print(n7)

# print(np.vstack((n5,n6)))   # vertically aligns n5 over n6

# # print(np.hstack((n5,n6)))   # not possible due to difference in rows

# print(np.hstack((n6,n7)))  # horizontally aligns n7 after n6

# print(np.concatenate((n5,n6),axis=0))

# print(np.concatenate((n6,n7),axis=1))
