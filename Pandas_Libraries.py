import pandas as pd
import numpy as np

# n1 = np.array([[2,1,4,3,],[4,5,6,2],[3,5,4,6]])
# print(n1)
#
# n1 = np.array([[2,1,4,3,],[4,5,6,2],[3,5.5,4,6]])
# print(n1)
#
# n3 = np.array([[2,1,4,3,],[4,5,6,2],[3,5,'4',6]])
# print(n3)
#
# d1 = pd.DataFrame(n1)
# d1.columns= ['a','b','c','d']
# d1.index = ['p','q','r']
# print(d1)
# print(d1.dtypes)
#
# d1['b'] = [1,2.5,3]
# d1['c'] = [1,'2',3]
# print(d1)
# print(d1.dtypes)

students_data = {"Name": ['Atul', 'Aman' , 'Pavan' , 'Nikhil' , 'Raman'],
                 "Age": [10,12,14,11,13],
                 "City": ['Delhi','Mumbai','Delhi' , 'Delhi' , 'Mumbai']}
# print(students_data)

d2 = pd.DataFrame(students_data)
print(d2)

print(d2.loc[1])        # Prints 1st row
print(d2.loc[1].Name)        # Prints 1st row name

d2.loc[1,'Name'] = 'Ajay'
print(d2)
