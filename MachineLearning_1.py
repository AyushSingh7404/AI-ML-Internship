# # # # # # Machine Learning # # # # # # #
# # A process to let a software or an application learn from historical data using mathematical algorithms to make some predictions or forecast outcome of events that may happen in the future.
# # For example,
# # Forecasting weather (sunny, rainy or cloudy) based on readings like temperature, wind speed, wind direction, etc.
# # Predicting Sales of an outlet or an item based on different factors such as advertisement costs, MRP, location, Size of outlet, etc.

# # # # Types of Machine Learning # # # #
# # # Supervised Machine Learning # # #
# # A machine learning process where we will use labelled data and here the desired outcome is already present in the historical data
# # Classification - A Machine learning model will predict a category out of all possibilities
# # Regression - A machine learning model will predict a continuous value
# # # Unsupervised Machine Learning # # #
# # A machine learning process where we use unlabelled data and here the desired outcome is not present in the historical data
# # # Reinforcement Machine Learning # # #
# # A machine learning process where reward and punishment mechanism is used.
# # It will be done with the help of 5 units -
# # Agent
# # Action
# # Environment
# # Reward
# # Punishment

# # # # # Classification in Machine Learning # # # # #

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/Iris.csv')
pd.set_option('display.max_columns', None)
# # print(df.head())
# # print(df['Species'].value_counts())
#
# # # Build a machine learning model which can predict or identify Species of a flower if 'SepalLengthCm', 'SepalWidthCm ','PetalLengthCm', 'PetalWidthCm' is known.
#
# # # # # # K-Nearest-Neighbors or K-Neighbors-Classifier # # # # #
#
# # print(df.columns)
x1 = df['SepalLengthCm']
x2 = df['SepalWidthCm']
x3 = df['PetalLengthCm']
x4 = df['PetalWidthCm']

sl = 2.4
sw = 2.9
pl = 3.4
pw = 3.5

# # Using Euclidean distance formula to calculate distance from all given data points in the data
#
df['distances'] = np.sqrt((x1-sl)**2 + (x2 - sw)**2 + (x3 - pl)**2 + (x4 - pw)**2)
df = df.sort_values('distances')
# print(df.head(7))
# # # Conclude out of the nearest 7 data points in the data from given data point to predict majority belongs to 'Iris-versicolor'. So predicted species of flower is Iris-versicolor

# # # # # Using Scikit-Learn for Machine Learning Classification Model # # # # #

df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/Iris.csv')
# print(df.head())

df1 = df.drop(['Id'], axis=1)  # Since ID is unique, so we cannot use it for machine learning
# print(df1.head())

X = df1.drop(['Species'], axis=1).values
y = df1['Species'].values

# Divide the data into two parts ⇒ Data for training & Data for Evaluation or validation
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0)    # Here training is done on 70% of the data, and random_state is used to reset the data everytime so that it reverts to the same previous stage, otherwise the evaluation will change everytime which changes the output, and instead of 0 we can use any integer

from sklearn.neighbors import KNeighborsClassifier    # import algorithm from scikit-learn
model1 = KNeighborsClassifier(n_neighbors=5)          # Models to be trained
model1.fit(X_train, y_train)
# print(model1.fit(X_train, y_train))

# # Evaluate Model Performance on training data
# print((model1.predict(X_train) == y_train).sum()/len(X_train))
# print((model1.predict(X_test) == y_test).sum()/len(X_test))

sl = 2.4
sw = 2.9
pl = 3.4
pw = 3.5
# print(model1.predict([[sl,sw,pl,pw]]))
# # Here the model is 97 % accurate not only for trained data but for untrained data as well

# # Tune the number of neighbors # #
training_accuracy = []
test_accuracy = []
for i in range(1,11):
    model2 = KNeighborsClassifier(n_neighbors=i)    # define model to be trained
    model2.fit(X_train, y_train)
    training_accuracy.append((model2.predict(X_train) == y_train).sum()/len(X_train))
    test_accuracy.append((model2.predict(X_test) == y_test).sum()/len(X_test))

# plt.plot(range(1,11), training_accuracy, label='Training Accuracy', marker='o')
# plt.plot(range(1,11), test_accuracy, label='Test Accuracy', marker='o')
# plt.xlabel('Number of Neighbors')
# plt.ylabel('Accuracy')
# plt.legend()
# plt.show()
# # Here the test accuracy is the same throughout the evaluation but training accuracy is not, but here they are closest if we are using neighbors 4 & 5


# # Feature Selection # #

# sns.pairplot(df1, hue='Species') # hue will define the colors here we have three colors, so hue will give 3 colors
# plt.show()
# print(df1.columns)
# Here from the pair plot we can see that PetalLengthCm & PetalWidthCm have the 3 species most separated among all the other plots

X2 = df1[['PetalLengthCm', 'PetalWidthCm']]
y2 = df1['Species']

# # Build a model using only 'PetalLengthCm' & 'PetalWidthCm' and evaluate model performance # #

from sklearn.model_selection import train_test_split
X2_train, X2_test, y2_train, y2_test = train_test_split(X2, y2, test_size=0.3, random_state=0)

from sklearn.neighbors import KNeighborsClassifier  # import algorithm from scikit-learn
model3 = KNeighborsClassifier(n_neighbors=5)  # define model to be trained
model3.fit(X2_train, y2_train)  # train model

print(model3.score(X2_train,y2_train))
print(model3.score(X2_test,y2_test))
