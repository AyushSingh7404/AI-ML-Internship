import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/customer_churn.csv')
pd.set_option('display.max_columns', None)

# print(df.head())

df['Churn'].value_counts()

# # # # # Build a predictive model using given data to predict "Churn" status of a customer based on features given in data # # # # #

# # Now before doing anything in a project, see what columns you can remove either they are useless or have null value

df1 = df.drop('customerID' , axis = 'columns')
# print(df1.head())

# print(df1.dtypes)

# # Here total charges is of object type, so let's change it bcz ml requires numerical value

# # astype() - to convert data type of data column
# df1['TotalCharges'].astype(float)
# # It will not work because we have some blank spaces as well

def fix_total_charges(charges):
   try:
    return float(charges)
   except:
    return np.nan    # It will make blank spaces null value

df1['TotalCharges'] = df1['TotalCharges'].apply(fix_total_charges)

# print(df1.isna().sum())
# # Comparing the data to see hoe much null value we have
# print(len(df1))
# print(df1['TotalCharges'].isna().sum()/len(df1))
# Since the difference is high, so drop the values
# df1.dropna(inplace=True)
df1 = df1.dropna()

# print(df1.isna().sum())

# print(df1.nunique())
df_non_num = df1.select_dtypes(include = 'object')
# print(df_non_num.head())

# # print(df_non_num.columns)
#
# for cols in df_non_num.columns:
#     print(cols , "-" , df_non_num[cols].unique())
#     print()

def fix_no(value):
    if value in ['No', 'No internet service', 'No phone service']:
        return 'No'
    else :
        return value
#
df2 = df1.applymap(fix_no)
# # print(df2.head(5))
#
# # for col in df2.columns:
# #     print(col, "-", df2[col].unique())
#
# non_num_columns = df2.select_dtypes(include = 'object').columns
# num_columns = df2.select_dtypes(exclude = 'object').columns
#
# # print(non_num_columns)
#
# # print(num_columns)
#
# # plt.figure(figsize=(15,20))
# # i = 0
# # for col in non_num_columns:
# #     i = i+1
# #     plt.subplot(5,3,i)
# #     sns.countplot(x=col, hue='Churn', data=df2)
# #     plt.xticks(rotation=90)
# #     if i==15:
# #         break
# # plt.tight_layout()
# # plt.show()
#
# # print(num_columns)
#
# df_num = df2[num_columns]
# df_num['Churn'] = df2['Churn']
# # print(df_num.head(5))
#
# # sns.pairplot(df_num , hue = 'Churn')
# # plt.show()
#
# # print(df2[num_columns].corr())
# # print( )
# # print(df2.head())
#
# # # # # # Data Encoding # # # # #
#
# # To convert values into numerical forms
# # Ordinal → if values can be ordered, such as - low,medium, high
# # Nominal → if values can't be ordered, such as - 'Delhi','Mumbai','Chennai'
#
# # # For ordering of 2 different types of data (such as Male/Female) we can use 0 & 1 for data encoding by forcefully doing the numbering. This can also be done if the data is ordinal
# # # For more than 2 data we cannot forcefully number and also the data would be nominal then we have to do data encoding
#
# # print(df2['InternetService'].unique())
# # print(df2['Contract'].unique())
# # print(df2['PaymentMethod'].unique())
#
# # for cols in non_num_columns:
# #     print(cols, "-", df2[cols].unique())
# #     print()
#
# # # Label Encoding

df2['gender'] = df2['gender'].map({'Female': 0, 'Male': 1})
df2['Partner'] = df2['Partner'].map({'No': 0, 'Yes': 1})
df2['Dependents'] = df2['Dependents'].map({'No' : 0 , 'Yes' : 1})
df2['PhoneService'] = df2['PhoneService'].map({'No' : 0 , 'Yes' : 1})
df2['MultipleLines'] = df2['MultipleLines'].map({'No' : 0 , 'Yes' : 1})
df2['OnlineSecurity'] = df2['OnlineSecurity'].map({'No' : 0 , 'Yes' : 1})
df2['OnlineBackup'] = df2['OnlineBackup'].map({'No' : 0 , 'Yes' : 1})
df2['DeviceProtection'] = df2['DeviceProtection'].map({'No' : 0 , 'Yes' : 1})
df2['TechSupport'] = df2['TechSupport'].map({'No' : 0 , 'Yes' : 1})
df2['StreamingTV'] = df2['StreamingTV'].map({'No' : 0 , 'Yes' : 1})
df2['StreamingMovies'] = df2['StreamingMovies'].map({'No' : 0 , 'Yes' : 1})
df2['Contract'] = df2['Contract'].map({'Month-to-month' : 0 , 'One year' : 1 , 'Two year' : 2})
df2['PaperlessBilling'] = df2['PaperlessBilling'].map({'No' : 0 , 'Yes' : 1})
df2['Churn'] = df2['Churn'].map({'No' : 0 , 'Yes' : 1})

# # print(df2.head(3))
#
# # # One hot encoding
df3 = pd.get_dummies(df2, columns=['InternetService', 'PaymentMethod'])
# # print(df.head(3))
#
X = df3.drop('Churn', axis='columns')
y = df3['Churn']
#
# # print(y.value_counts())
#
# # # Under sampling
from imblearn.under_sampling import RandomUnderSampler
rus = RandomUnderSampler()
X_rus, y_rus = rus.fit_resample(X, y)
# # print(y_rus.value_counts())
#
# # # Over sampling
from imblearn.over_sampling import RandomOverSampler
ros = RandomOverSampler()
X_ros, y_ros = ros.fit_resample(X, y)
# print(y_ros.value_counts())

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X_ros, y_ros, test_size=0.2, random_state=5)
#
from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()
X_trainScaled = scaler.fit_transform(X_train)
X_testScaled = scaler.transform(X_test)

from sklearn.neighbors import KNeighborsClassifier
model1 = KNeighborsClassifier(n_neighbors=5)
model1.fit(X_trainScaled, y_train)
# # print(model1.fit(X_trainScaled, y_train))
#
# # print(model1.score(X_trainScaled, y_train))
# # print(model1.score(X_testScaled, y_test))
#
#
# # # # # # # MODEL EVALUATION # # # # # #

from sklearn.metrics import confusion_matrix, classification_report
ypredTrain = model1.predict(X_trainScaled)
ypredTest = model1.predict(X_testScaled)

# print(confusion_matrix(y_train, ypredTrain))
# print(classification_report(y_train, ypredTrain))
#
# print(confusion_matrix(y_test, ypredTest))
# print(classification_report(y_test, ypredTest))





# from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
#
# # Calculate metrics for training data
# train_accuracy = accuracy_score(y_train, ypredTrain)
# train_precision = precision_score(y_train, ypredTrain)
# train_recall = recall_score(y_train, ypredTrain)
# train_f1 = f1_score(y_train, ypredTrain)
#
# # Calculate metrics for testing data
# test_accuracy = accuracy_score(y_test, ypredTest)
# test_precision = precision_score(y_test, ypredTest)
# test_recall = recall_score(y_test, ypredTest)
# test_f1 = f1_score(y_test, ypredTest)
#
# # Print results
# print(f"Training Accuracy: {train_accuracy:.4f}")
# print(f"Training Precision: {train_precision:.4f}")
# print(f"Training Recall: {train_recall:.4f}")
# print(f"Training F1-score: {train_f1:.4f}\n")
#
# print(f"Testing Accuracy: {test_accuracy:.4f}")
# print(f"Testing Precision: {test_precision:.4f}")
# print(f"Testing Recall: {test_recall:.4f}")
# print(f"Testing F1-score: {test_f1:.4f}")






# # # # # # DECISION TREE CLASSIFIER # # # # # #

# # from sklearn.tree import DecisionTreeClassifier
# #
# # train_acc = []
# # test_acc = []
# # #
# # for depth in range(1, 10):
# #     model2a = DecisionTreeClassifier(max_depth=depth, criterion='entropy')
# #     model2a.fit(X_trainScaled, y_train)
# #
# #     train_acc.append(model2a.score(X_trainScaled, y_train))
# #     test_acc.append(model2a.score(X_testScaled, y_test))                     
# #
# # # plotting
# # plt.plot(range(1, 10), train_acc, label='train_acc', marker='*')
# # plt.plot(range(1, 10), test_acc, label='test_acc', marker='*')
# #
# # plt.legend()
# # plt.show()

# from sklearn.tree import DecisionTreeClassifier

# model2 = DecisionTreeClassifier()
# model2.fit(X_trainScaled, y_train)

# # print(model2.score(X_trainScaled, y_train))
# # print(model2.score(X_testScaled, y_test))

# from sklearn import tree
# plt.figure(figsize=(15, 10))
# tree.plot_tree(model2)
# # plt.show()


from sklearn.tree import DecisionTreeClassifier

model2 = DecisionTreeClassifier()
model2.fit(X_trainScaled, y_train)

print(model2.score(X_trainScaled, y_train))
print(model2.score(X_testScaled, y_test))

print(classification_report(y_train, model2.predict(X_trainScaled)))
print(classification_report(y_test, model2.predict(X_testScaled)))

# Create the decision tree formed 

from sklearn import tree
plt.figure(figsize=(15, 10))
tree.plot_tree(model2)
plt.show()

