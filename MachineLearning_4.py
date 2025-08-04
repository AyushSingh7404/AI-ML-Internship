import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/wine.csv')
df.head()

X = df.drop('Target', axis='columns')
y = df['Target']

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()
X_trainScaled = scaler.fit_transform(X_train)
X_testScaled = scaler.transform(X_test)

from sklearn.tree import DecisionTreeClassifier
# model = DecisionTreeClassifier(max_depth=3)
# model = DecisionTreeClassifier(max_leaf_nodes=4)
model = DecisionTreeClassifier(min_samples_leaf=5)
model.fit(X_train, y_train)

from sklearn import tree
plt.figure(figsize=(25, 10))
tree.plot_tree(model, feature_names= X_train.columns)
plt.show()

