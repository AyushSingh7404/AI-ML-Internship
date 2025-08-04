import columns
import matplotlib.pyplot as plt
import pandas as pd
# df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/titanic.csv')
# print(df.head())
df = pd.read_csv('titanic.csv')
pd.set_option('display.max_columns', None)
# print(df.head())
#
# print(df.columns)    #Prints all the columns
#
# print(df.dtypes)
# print(df.shape)

# print(df.nunique())   # Number of unique values in each data column
# print(df['Survived'])

# # # Univariate Analysis -> Categorical column

# unique() => all unique values in a data column
# print(df['Survived'].unique())

# value_counts() => frequency or count of each unique value
# print(df['Survived'].value_counts())
# df['Survived'].value_counts().plot.bar()
# plt.show()

# print(df['Pclass'].unique())
# print()
# print(df['Pclass'].value_counts())
# df['Pclass'].value_counts().plot.bar()
# plt.show()
#
# print(df['Sex'].unique())
# print()
# print(df['Sex'].value_counts())
# df['Sex'].value_counts().plot.bar()
# plt.show()
#
# print(df['SibSp'].unique())
# print()
# print(df['SibSp'].value_counts())
# df['SibSp'].value_counts().plot.bar()
# plt.show()
#
# print(df['Pclass'].unique())
# print()
# print(df['Pclass'].value_counts())
# df['Pclass'].value_counts().plot.bar()
# plt.show()     # Here the plotting does not have correct order because it is coming from here(df['Pclass'].value_counts()) so the order present in this value makes the order of the plot
# to correct it change the data by sorting the data
# df['Pclass'].value_counts().sort_index().plot.bar()
# plt.show()

# print(df['Parch'].unique())
# print()
# print(df['Parch'].value_counts())
# df['Parch'].value_counts().plot.bar()
# plt.show()
#
# print(df['Embarked'].unique())
# print()
# print(df['Embarked'].value_counts())
# df['Embarked'].value_counts().plot.bar()
# plt.show()

# identifying missing values in the data
# print(df.isna())
# print(df.isna().sum())

# # # Univariate Analysis - Non-categorical columns

# print(df['Age'].mean())
# print(df['Age'].median())
#
# print(df['Age'].unique())
#
# print(df['Age'].value_counts())
#
# print(df['Age'].std())
# print(df['Age'].var())
#
# print(df['Fare'].mean())
# print(df['Fare'].median())
#
# print(df['Embarked'].mode())

# # **Data filtering**

# print(df.head())
# print(df.shape)
# print(df.head(3))

# Filter all passengers of class 2

# print(df['Pclass'] == 2)
# print((df['Pclass'] == 2).sum())
# df_class_2 = df[df['Pclass'] == 2]
# print(df_class_2.head())

# Filter all passengers of class 2

# df_age_less_than_average = df[df['Age'] < df['Age'].mean()]
# print(df_age_less_than_average.head(4))

# filter all female passengers travelling in class 3

# print(df[(df['Sex'] == 'female') & (df['Pclass'] == 3)])

# Male passengers travelling in class 1 or class 2 and having age more then 50

# print(df[(df['Sex'] == 'male') & ((df['Pclass'] == 1) | (df['Pclass'] == 1)) & (df['Age'] > 50)])

# print(((df['Pclass'] == 1) | (df['Pclass'] == 2)).sum())
# print(df['Pclass'].isin([1,2]).sum())  # isin work as or function

# # Treating missing values in a data frame
#
# # print(df.isna().sum())
# print("Percentage of missing values - ")
# print()
# print(df.isna().sum()/len(df)*100)

# PassengerId     0.000000
# Survived        0.000000
# Pclass          0.000000
# Name            0.000000
# Sex             0.000000
# Age            19.865320
# SibSp           0.000000
# Parch           0.000000
# Ticket          0.000000
# Fare            0.000000
# Cabin          77.104377   # If the error is very much or of significant amount than we have to delete that particular column
# Embarked        0.224467   # If we have error less than 1 percent for huge data set than we can delete that row

# Cabin column has almost 77 percent values missing, which means this column is having the majority of values missing
# It makes this column less important column for this data
# So we can remove this data column

df_1 = df.drop(columns=['Cabin'])
# print(df_1)
# # the column is not deleted from the main data
# print(df.head(3))
# print(df_1.head(3))
#
# print(df_1.isna().sum())
#
# # Embarked column has just 2 values missing - removing these two rows will not much affect the data
#
# print(df_1.dropna())    # Drops all the missing value rows
# # Which we don't want because we have to print thw rows which have age missing
# # For that we can do

df_2 = df_1.dropna(subset=['Embarked'])
# print(df_2)

# print(df_2.isna().sum())

# Here in age it can be an important data column with some important insights about data
# We have more than 80% values are known
# We can calculate mean or median to fill in the blanks spots

# print(df_2['Age'].mean())
# print(df_2['Age'].median())
# hence both of the values are very identical so we can us either of them

# df_2['Age'] = df_2['Age'].fillna(29)
# print(df_2['Age'])
# print(df_2.isna().sum())
#
# print(df_2['Age'].mean())
# print(df_2['Age'].median())

# # filling up missing values with leading or previous value in the cell
# df_x1 = df.copy()
# # print(df_x1.isna().sum())
# # find out where the values are missing in embarked

# # print(df_x1[df_x1['Embarked'].isna()])
# print(df_x1.loc[[60,61,62,828,829,830]])

# # fill Embarked missing values with previous cell value in the data column
# df_x1['Embarked'] = df_x1['Embarked'].fillna(method='pad')
# print(df_x1['Embarked'])
# print(df_x1.loc[[60,61,62,828,829,830]])

# df_x2 = df.copy()
# print(df_x2.isna().sum())

# # fill Embarked missing values with next cell value in the data column

# df_x2['Embarked'] = df_x2['Embarked'].fillna(method = 'bfill')
# print(df_x2.loc[[60,61,62,828,829,830]])


# # Bivariate Analysis - Between two categorical columns


# print(df_2.head())

# Number of Survived passengers from each passenger class
# print(pd.crosstab(df_2['Pclass'], df_2['Survived']))
# pd.crosstab(df_2['Pclass'], df_2['Survived']).plot.bar()
# plt.show()  # helps in plotting in pycharm

# print(df_2.head())

# Number male and female surived and non-survived passengers
# print(pd.crosstab(df_2['Sex'], df_2['Survived']))
# pd.crosstab(df_2['Sex'], df_2['Survived']).plot.bar()
# plt.show()

# print(df_2.head(3))

# Average age of male and female traveller
# print(df['Age'].mean())
# for group in df_2.groupby('Sex'):  # it prints tuple so we have to corrct it
#     print(group)
#     print("********************")
# To correct the tuple formate we have to do this
# for category,group in df_2.groupby('Sex'):
#   print(category)
#   print(group['Age'].mean())
#   print("****************")

# df_2.groupby('Sex')['Age'].mean()

# Average, minimum and maximum fare paid by passengers from each class

# print(df_2.groupby('Pclass')['Fare'].mean())
# print(df_2.groupby('Pclass')['Fare'].max())
# print(df_2.groupby('Pclass')['Fare'].min())
# # OR
# print(df_2.groupby('Pclass')['Fare'].agg(['mean','median','sum','min','max','count']))
#

# # Bivariate Analysis - 2 Continous Columns


# df_2.head(3)
# print(df_2[['Age' , 'Fare']].corr())

import matplotlib.pyplot as plt

# plt.scatter(df_2['Age'], df_2['Fare'])
# plt.xlabel('Age')
# plt.ylabel('Fare')
# plt.title('Age vs Fare')
# plt.show()

# x1 = df_2['Age']
# y1 = df_2['Fare']
#
# n1 = ((x1-x1.mean())*(y1-y1.mean())).sum()
#
# d1 = (((x1 - x1.mean())**2).sum() * ((y1-y1.mean())**2).sum())**0.5
#
# c1 = n1/d1
# print(c1)
df_number = df.select_dtypes(include = 'number')
import seaborn as sns
import numpy as np
sns.heatmap(df_number.corr(), annot=True, fmt='.2f', cmap='coolwarm')
plt.show()
sns.histplot(np.log(df['Age']))
plt.show()
