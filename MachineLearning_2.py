import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/wine.csv')
pd.set_option('display.max_columns', None)
# print(df.head())

# print(df['Target'].value_counts())

# sns.pairplot(df, hue='Target')
# plt.show()

X = df.drop('Target', axis=1)
y = df['Target']

# # Split the data # #
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

from sklearn.neighbors import KNeighborsClassifier
knnModel1 = KNeighborsClassifier()
knnModel1.fit(X_train, y_train)

# print("Training Data Accuracy", knnModel1.score(X_train, y_train))
# print("Test Data accuracy", knnModel1.score(X_test, y_test))
# Here the accuracy is neither good nor poor, it's moderate because we have too much variation in data some are in 100's some in the 1000's and some are in decimals(0.1's) which affect the accuracy of the model very significantly.
# To solve this issue we

# # # # # # Data Scaling # # # # # #
# to scale down the values of data column without loss of information
# Min Max Scaling
# Standard Scaler

# # Min Max Scaler
n1 = np.array([2,5,1,8,9,7]).reshape(-1,1)
# print(n1)
#
# print((n1-n1.min())/(n1.max()-n1.min()))
# we get value from 0 to 1

from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()
scaler.fit(X_train)

xtrainScaled = scaler.transform(X_train)
xtestScaled = scaler.transform(X_test)

from sklearn.neighbors import KNeighborsClassifier
knnModel2 = KNeighborsClassifier()
knnModel2.fit(xtrainScaled, y_train)

# print("Training Data Accuracy", knnModel2.score(xtrainScaled, y_train))
# print("Test Data accuracy", knnModel2.score(xtestScaled, y_test))
# Performance of the model will increase on doing data scaling

# # # Prediction # # #

print(X_test.values[10])

scaler.transform(X_test.values[10].reshape(1,-1))
print(scaler.transform(X_test.values[10].reshape(1,-1)))

print(knnModel2.predict(scaler.transform(X_test.values[10].reshape(1,-1))))
# # # The above practice is called model tuning using data scaling
