import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/Big_Mart_Sales_Figure.csv')
pd.set_option('display.max_columns', None)
# print(df.head())

# print(df.dtypes)
# print(df.isna().sum())
# print(df.isna().sum()/len(df))
# print(df.shape)
# print(df.nunique())
# print(df['Item_Fat_Content'].unique())

# def fix_fat_content(fat_type):
#     if fat_type in ('Low Fat', 'low fat','LF'):
#         return 'low fat'
#     else:
#         return 'regular'

# print(fix_fat_content('Low Fat'))
# print(fix_fat_content('Regular'))

# apply() -> used to apply a user defined function on each value of a data column
# df['Item_Fat_Content'] = df['Item_Fat_Content'].apply(fix_fat_content)
# print(df['Item_Fat_Content'])

# print(df.nunique())
# print(df['Item_Fat_Content'].unique())

# print(df['Item_Type'].unique())
# print(df['Item_Type'].value_counts())

# print(df.isna().sum())
# print(df['Item_Weight'].mean())

# # average Item weight of each type of fat content
# print(df.groupby('Item_Fat_Content')['Item_Weight'].mean())
#
# # average item weight of each item type
# print(df.groupby('Item_Type')['Item_Weight'].mean())

# print(df.groupby('Item_Type')['Item_Weight'].transform('mean'))
df['Item_Weight'] = df['Item_Weight'].fillna(df.groupby('Item_Type')['Item_Weight'].transform('mean'))
# The above function will fill the non-filled branches of Item weight of each Item type with their respective mean Item weight
# print(df.head(4))
# print()
# print(df.isna().sum())

# # If we want to check whether the values are even filled or not we can do this
# print(df.tail(5))
# # Here we can see that we have the item weight for both soft drinks as equal this is because they are for same item type

# print(df['Outlet_Size'].unique())
# print(df['Outlet_Size'])
# print(df['Outlet_Size'].value_counts())
# print(pd.crosstab(df['Outlet_Type'], df['Outlet_Size']))
# print(pd.crosstab(df['Outlet_Location_Type'], df['Outlet_Size']))
# # Now which one to use for data filling Outlet_Type or Outlet_Location_Type we can do by seeing their value counts
# print(df['Outlet_Location_Type'].value_counts())
# # Now we can clearly see that the data is much more distributed in Outlet_Location_Type whereas in Outlet_Type is it very much biased, so we will not use those kind of data
# # So we should use Outlet_Location_Type

def fix_outlet_size(out_loc_type):
    if out_loc_type in ['Tier 1', 'Tier 2']:
        return 'Small'
    else:
        return 'High'

df['Outlet_Location_Type'] = df['Outlet_Location_Type'].apply(fix_outlet_size)
# print(df['Outlet_Location_Type'])

df['Outlet_Size'] = df['Outlet_Size'].fillna(df['Outlet_Location_Type'].apply(fix_outlet_size))
# print(df.head())
# print(df.isna().sum())


# # # # # Assignment:
# # Calculate co-relation between numerical columns & plot heat map
# # Box-plot & Histogram plot on Item_Outlet_Sales
# # Identify %ge outliers if it is there in sales

df_number = df.select_dtypes('number')
# print(df_number.corr())
import seaborn as sns
# sns.heatmap(df_number.corr(), annot=True, fmt='.2f')
# plt.show()
#
# # Box-plot & Histogram plot on Item_Outlet_Sales
# plt.figure(figsize=(12,6))
#
# plt.subplot(1,2,1)
# sns.boxplot(df['Item_Outlet_Sales'])
#
# plt.subplot(1,2,2)
# sns.histplot(df['Item_Outlet_Sales'])
# plt.show()

# # Box-plot & Histogram plot on Item_Outlet_Sales
# plt.figure(figsize=(12,6))
#
# plt.subplot(1,2,1)
# sns.boxplot(np.log(df['Item_Outlet_Sales']))
#
# plt.subplot(1,2,2)
# sns.histplot(np.log(df['Item_Outlet_Sales']))
# plt.show()

# # Outlier detection using box plot
q1 = np.log(df['Item_Outlet_Sales']).quantile(0.25)
q3 = np.log(df['Item_Outlet_Sales']).quantile(0.75)
iqr = q3 - q1
lower_limit = q1 - 1.5*iqr
upper_limit = q3 + 1.5*iqr
# print(lower_limit, upper_limit)
# print()
# print((((np.log(df['Item_Outlet_Sales']) >= lower_limit) & (np.log(df['Item_Outlet_Sales']) <= upper_limit)).sum())/len(df))

# # Outlier detection using standard deviation
mean_sales = np.log(df['Item_Outlet_Sales']).mean()
std_sales = np.log(df['Item_Outlet_Sales']).std()
# Third standard deviation
lower_fence = mean_sales - 3*std_sales
upper_fence = mean_sales + 3*std_sales
# print((((np.log(df['Item_Outlet_Sales']) >= lower_fence) & (np.log(df['Item_Outlet_Sales']) <= upper_fence)).sum())/len(df))

sns.histplot(np.log(df['Item_Outlet_Sales']))
plt.axvline(lower_limit, color='r')
plt.axvline(upper_limit, color='r')
plt.show()
