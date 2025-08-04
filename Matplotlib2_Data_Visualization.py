import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('https://raw.githubusercontent.com/bipulshahi/Dataset/main/Walmart.csv')
pd.set_option('display.max_columns', None)

# print(df.head(5))

# Total Number of orders made from each state
# Total quantity sold from each category
# Number of orders of each category from each state
# Total quantity sold from each category from each state
# Average of sales and profit made by each category
# Total of sales profit made by each category
# Processing time of each order -> difference between ship date and order date
# Total sales and profit made in each year

# 1st query:
# print(df['State'].unique())
# print(df['State'].value_counts())

# 2nd Query:
# print(df.groupby('Category')['Quantity'].sum())

# 3rd Query:
# df_state_category = df.groupby('State')['Category'].value_counts().unstack().fillna(0)
# print(df_state_category)
# # OR
# df_state_category = pd.crosstab(df['State'], df['Category'])
# print(df_state_category)
# # unstack() will convert the raw data into matrix form

# 4th Query
# df_state_cat_quantity = df.groupby(['State', 'Category'])['Quantity'].sum().unstack().fillna(0)
# print(df_state_cat_quantity.head(4))

# 5th query
# print(df.groupby('Category')[['Sales', 'Profit']].mean())

# 6th Query
# print(df.groupby('Category')[['Sales', 'Profit']].sum())

# 7th Query
# print(df.dtypes)
# print(df['Ship Date']-df['Order Date'])  # It is not possible to subtract two strings, but we want the dates in a format so that they can be subtracted, so we should convert them into date format by this method
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df['Order Date'] = pd.to_datetime(df['Order Date'])
# print(df.dtypes)
df['ProcessingTime'] = df['Ship Date']-df['Order Date']
# print(df['ProcessingTime'])
# print(df.head(5))

# 8th Query
# print(df.groupby('OrderYear')[['Sales', 'Profit']].sum().unstack().fillna(0))    # We can do this as well, but can't because we have to have a column named as OrderYear which we don't have so now let's first add that column
# But how do we find the years of Order we only have  date, so what we can do is that we can extract year form that date by doing this:
df['OrderYear'] = df['Order Date'].dt.year
df['OrderMonth'] = df['Order Date'].dt.month
df['OrderDay'] = df['Order Date'].dt.day
# print(df.groupby('OrderYear')[['Sales', 'Profit']].sum().fillna(0))   # Here we don't use .unstack() because we don't want to have it unstacked
# print(df.head(4))
# Now let us see the columns
# print(df.columns)
# Now let us see how we can reorder the columns
reordered_columns = ['Order ID', 'Order Date', 'Ship Date', 'ProcessingTime', 'OrderYear', 'OrderMonth', 'OrderDay',
                     'Customer Name', 'Country', 'City', 'State', 'Category', 'Product Name', 'Sales', 'Quantity',
                     'Profit']
df = df.reindex(columns=reordered_columns)
# print(df.head(4))

# # Now let's plot the quantity of each category
# print(df.groupby('Category')['Quantity'].sum())
# df.groupby('Category')['Quantity'].sum().plot.bar()
# plt.show()
#
# # Now let's plot the number of orders of each category
# print(df['Category'].value_counts())
# df['Category'].value_counts().plot.bar()
# plt.show()

# # Now what if we want to plot them together
# # We can do that by converting them into a single data frame
df_category_quantity = df.groupby('Category')['Quantity'].sum().reset_index()
# print(df_category_quantity)
df_category_order_count = df['Category'].value_counts().reset_index()
# print(df_category_order_count)
# # These two data frames are having one column common
# # Using common column we can merge them
df_category_detail = pd.merge(df_category_quantity, df_category_order_count, on='Category')
# print(df_category_detail)
# df_category_detail.plot.bar(x='Category')  # , y=['Quantity','Category'])  # here the y is not to be plotted
# plt.show()
#
# # Now if we want to sort the given data
df_category_details = df_category_detail.sort_values('Quantity', ascending=False)


# # the above function is use dto
# print(df_category_detail)
# df_category_details.plot.bar(x='Category')  # , y=['Quantity','Category'])  # here the y is not to be plotted
# plt.show()

# # now let's adjust figure size
# df_category_details.plot.bar(x='Category', figsize=(12, 9))
# plt.show()

# # Now for a line graph we can do this
# df_category_details.plot.line(x='Category' , figsize = (12,6))
# plt.show()
# # For point at the changing point in a line graph we use markers
# df_category_details.plot.line(x='Category', figsize=(12,6), marker='o')
# plt.show()

# # Now we are going to make a scatter graph, but it requires y value as well
# df_category_details.plot.scatter(x='Category' , y = 'Quantity' , figsize = (12,6) , marker = 'o')
# plt.show()
# The main problem here is that x-axis values are continuously overlapping
# So to remove it we are going to use matplotlib to plot

# plt.figure(figsize=(12,6))
# plt.bar(df_category_details['Category'],df_category_details['Quantity'])
# plt.xlabel('Category')
# plt.ylabel('Quantity')
# plt.title('Category vs Quantity')
# plt.xticks(rotation=90)  # It will rotate the naming of x-axis
# plt.show()

# # Now lets make 2 graphs in 1
# plt.figure(figsize=(12,6))
# plt.bar(df_category_details['Category'],df_category_details['Quantity'],width=0.7,label='Quantity')
# plt.bar(df_category_details['Category'],df_category_details['count'],width=0.4,label='Count')
# plt.legend()   # These are used to show the labels on the top right of the graph which are commonly known as legends
# plt.xlabel('Category')
# plt.ylabel('Quantity')
# plt.title('Category vs Quantity')
# plt.xticks(rotation=90)
# plt.show()

# plt.figure(figsize=(12,6))
# plt.scatter(df_category_details['Category'],df_category_details['Quantity'],marker='*',label='Quantity')
# plt.scatter(df_category_details['Category'],df_category_details['count'],marker='*',label='Count')
# plt.legend()   # These are used to show the labels on the top right of the graph which are commonly known as legends
# plt.xlabel('Category')
# plt.ylabel('Quantity')
# plt.title('Category vs Quantity')
# plt.xticks(rotation=90)
# plt.show()

# plt.figure(figsize=(12,6))
# plt.plot(df_category_details['Category'],df_category_details['Quantity'] , label = 'Quantity' , marker = '*')
# plt.plot(df_category_details['Category'],df_category_details['count'] , label = 'Count' , marker = '*')
# plt.legend()
# plt.xlabel('Category')
# plt.ylabel('Quantity')
# plt.title('Category vs Quantity')
# plt.xticks(rotation = 90)
# plt.show()

# This function is for later use to give different colors to profit and loss scatters
def profit_status(profit_value):
    if profit_value > 0:
        return 'green'
    else:
        return 'red'


df['Profit'].apply(
    profit_status)  # for applying a function somewhere and we put this in color to give the color to the scatters
# plt.figure(figsize=(12,6))
# # plt.scatter(df['Sales'],df['Profit'],color="red")  # If we are just using it we will get only red color for scatter now if we want to have different colors for profit and loss this we have to update the settings by creating a function like profit_status in this case
# plt.scatter(df['Sales'],df['Profit'],color=df['Profit'].apply(profit_status))
# plt.axhline(y=0, color='Violet', linestyle='--')  # It is used to show the difference in between profit and loss in ths case by x horizontal line
# plt.axvline(x=2000, color='Violet', linestyle='--')
# plt.xlabel('Sales')
# plt.ylabel('Profit')
# plt.title('Sales vs Profit')
# plt.show()

# Now to make the horizontal and vertical lines on the average value we will do this
av_profit = round(df['Profit'].mean(), 2)  # Rounds up the average value to 2 decimal places
av_sales = round(df['Sales'].mean(), 2)
# plt.figure(figsize=(12,6))
# plt.scatter(df['Sales'],df['Profit'],color=df['Profit'].apply(profit_status))
# plt.axhline(y=av_profit, color='Violet', linestyle='--', label = f"Average Profit - {av_profit}")  # Here the label tag is used to give labeling and f method for showing the average value
# plt.axvline(x=av_sales, color='Violet', linestyle='--', label = f"Average Sales - {av_sales}")
# plt.legend()
# plt.xlabel('Sales')
# plt.ylabel('Profit')
# plt.title('Sales vs Profit')
# plt.show()

# print(df.groupby('Category')['Profit'].sum())
# df.groupby('Category')['Profit'].sum().plot.bar()
# plt.show()

cat_profit_loss = df.groupby('Category')['Profit'].sum().reset_index()
# cat_profit_loss.plot.bar()
# plt.show()
# print(cat_profit_loss)
cat_profit_loss['Profit'].apply(lambda
                                    x: "red" if x < 0 else "green")  # Instead of using a user defined function we use lambda which is basically a one line function


# df.groupby('Category')['Profit'].sum().plot.bar(color=df.groupby('Category')['Profit'].sum().apply(lambda x: "red" if x < 0 else "green"))
# plt.show()

# plt.figure(figsize=(12, 8))
# plt.bar(cat_profit_loss['Category'],cat_profit_loss['Profit'], color=cat_profit_loss['Profit'].apply(lambda x: "red" if x < 0 else "yellow" if x < 7000 else "green"))
# plt.xticks(rotation=90)
# plt.xlabel('Category')
# plt.ylabel('Profit')
# plt.title('Category vs Profit')
# plt.show()

# # # OR

# def profit_color(profit_value):
#     if profit_value < 0:
#         return 'red'
#     elif profit_value < 7000:
#         return 'yellow'
#     else:
#         return 'green'

# # # Or

# profit_color = lambda profit_value : "red" if profit_value < 0 else "yellow" if profit_value < 7000 else "green"

# print(cat_profit_loss['Profit'].apply(profit_color))

# plt.figure(figsize=(12, 8))
# plt.bar(cat_profit_loss['Category'], cat_profit_loss['Profit'],
#         color=cat_profit_loss['Profit'].apply(profit_color))
# plt.xticks(rotation=90)
# plt.xlabel('Category')
# plt.ylabel('Profit')
# plt.title('Category vs Profit')
# plt.show()

# # print(df.head(3))
df['ProcessingTime'] = df['ProcessingTime'].dt.days
# Total sales, Total Quantity , Average profit , Average processing Time for each category
# df.groupby('Category')[['Sales','Quantity','Profit','ProcessingTime']].agg(['sum','mean'])

# Pivot ta le is used for aggregation as well
table_category = pd.pivot_table(data=df,
                                index='Category',
                                values=['Sales','Profit','Quantity','ProcessingTime'],
                                aggfunc={'Sales': np.sum,
                                         'Quantity': np.sum,
                                         'Profit': np.mean,
                                         'ProcessingTime': np.mean})
# print(table_category)

# # Now what if we want to plot more than one graph together we can use subplot function
# color_matrix = lambda value: 'red' if value<0 else 'green'
# color_values = table_category['Profit'].apply(color_matrix)
#
# plt.figure(figsize=(12,10))
# plt.subplot(2,2,1)      # the first 2,2 is for 2x2 representation because we have to plot 4 graphs
# plt.bar(table_category.index,table_category['Sales'],
#         color = color_values)
# plt.xticks(rotation = 90)
# plt.title('Total Sales')
#
# plt.subplot(2,2,2)
# plt.bar(table_category.index,table_category['Quantity'],
#         color = color_values)
# plt.xticks(rotation = 90)
# plt.title('Total Quantity')
#
# plt.subplot(2,2,3)
# plt.bar(table_category.index,table_category['Profit'],
#         color = color_values)
# plt.xticks(rotation = 90)
# plt.title('Average Profit')
#
# plt.subplot(2,2,4)
# plt.bar(table_category.index,table_category['ProcessingTime'],
#         color = color_values)
# plt.xticks(rotation = 75)
# plt.title('Average Processing Time')
#
# plt.tight_layout()     # used to avoid overlapping on x content of graph with another graph
# plt.show()


# # # # # #  Histogram plot # # # # # #

# plt.figure(figsize=(12, 6))
# plt.hist(df['Sales'], bins=50)      # The bins determine the width of a bar
# plt.xlabel('Sales')
# plt.ylabel('Frequency')
# plt.title('Sales Distribution')
# plt.show()

# print((df['Sales'] <= 500).sum()/len(df))
# print((df['Sales'] <= df['Sales'].mean()).sum()/len(df))
# # Here the difference in frequency is very high(75% data is very less and the rest 25% is very high so that the overall average becomes high), so we have to find a way to make a graph in some way that the graph gives us some valuable insights
# # To do that we can take help of logs
# plt.figure(figsize=(12, 6))
# plt.hist(np.log(df['Sales']), bins=50)
# plt.xlabel('Sales')
# plt.ylabel('Frequency')
# plt.title('Sales Distribution')
# # plt.show()
#
# log_sales = np.log(df['Sales'])
# print((log_sales <= log_sales.mean()).sum()/len(df))


# # # # # STATISTICS # # # # # #
# Measure of central tendency - mean, median , mode
# Measure of Dispersion - standard deviation & variance

# n1 = np.array([1,2,2,3,4,5])
# print(np.mean(n1))
# print(np.median(n1))
#
# n2 = np.array([1,2,2,3,4,5,60])
# print(np.mean(n2))
# print(np.median(n2))
# # Here the difference in mean and median is very high because the mean is affected by even a single higher value but median isn't
#
# student_marks = np.array([22,17,28,30,20,26,37,16,26,22,19])
# print(student_marks)
# print(len(student_marks))
# print(np.mean(student_marks))
# print(np.median(student_marks))
#
# variance_marks = ((student_marks - np.mean(student_marks))**2).mean()
# print(variance_marks)         # Show the distribution of data around mean
#
# std_deviation = np.sqrt(variance_marks)
# print(std_deviation)          # Square root of variance
#
# # Using standard deviation we find most likelihood region => Majority of data exist
# # Here we find how much data is enclosed within it's range the more we increase the std. deviation the more accurate we get on enclosing the data
# # Calculate region of 1st standard deviation
# print(np.mean(student_marks) - std_deviation)
# print(np.mean(student_marks) + std_deviation)
#
# # Calculate region of 2nd standard deviation
# # Data existing out of 2nd standard deviation are called outliers which are bad for a good distribution of data
# print(np.mean(student_marks) - 2 * std_deviation)
# print(np.mean(student_marks) + 2 * std_deviation)
#
# # Calculate region of 3rdd standard deviation
# print(np.mean(student_marks) - 3 * std_deviation)
# print(np.mean(student_marks) + 3 * std_deviation)
#
log_sales = np.log(df['Sales'])

std_dev_1_left = log_sales.mean() - log_sales.std()   # shows the left side of range
std_dev_1_right = log_sales.mean() + log_sales.std()  # shows the right side of range

std_dev_2_left = log_sales.mean() - 2 * log_sales.std()
std_dev_2_right = log_sales.mean() + 2 * log_sales.std()

std_dev_3_left = log_sales.mean() - 3 * log_sales.std()
std_dev_3_right = log_sales.mean() + 3 * log_sales.std()

# # %ge of data outside 2nd standard deviation
# print(((log_sales <= std_dev_2_left) | (log_sales >= std_dev_2_right)).sum()/len(log_sales))
#
# # %ge of data outside 3rd standard deviation
# print(((log_sales <= std_dev_3_left) | (log_sales >= std_dev_3_right)).sum()/len(log_sales))

# plt.figure(figsize = (12,6))
# plt.hist(log_sales , bins = 50)
# plt.axvline(x = std_dev_1_left , color = 'green')
# plt.axvline(x = std_dev_1_right , color = 'green')
# plt.axvline(x = std_dev_2_left , color = 'yellow')
# plt.axvline(x = std_dev_2_right , color = 'yellow')
# plt.axvline(x = std_dev_3_left , color = 'red')
# plt.axvline(x = std_dev_3_right , color = 'red')
# plt.xlabel('Log Transformed Sales')
# plt.ylabel('Frequency')
# plt.title('Sales Distribution')
# plt.show()


# # # # # BOXPLOT # # # # #

# plt.figure(figsize=(12, 6))
# plt.boxplot(log_sales)
# plt.xlabel('Sales')
# plt.ylabel('Frequency')
# plt.title('Sales Distribution')
# plt.show()

# plt.figure(figsize=(12, 6))
# plt.boxplot(df['Profit'])
# plt.xlabel('Sales')
# plt.ylabel('Frequency')
# plt.title('Sales Distribution')
# plt.show()

# plt.figure(figsize=(12, 6))
# plt.boxplot(df['Sales'])
# plt.xlabel('Sales')
# plt.ylabel('Frequency')
# plt.title('Sales Distribution')
# plt.show()

# print(log_sales.describe())
# # count    3203.000000
# # mean        4.202271
# # std         1.578391
# # min        -0.010050
# # 25%         2.967333  # 25% of data lies below this it is known as q1 (quantile 1)
# # 50%         4.108247  # 50% of data lies below this it is known as q2 which is median
# # 75%         5.374398  # 75% of data lies below this it is known as q3
# # max         9.546810
# # Now let's calculate the iqr value
# # IQR = Q3-Q1 = 5.37-2.96 = 2.41
# # Upper fence = Q3 + 1.5*IQR = 5.37 + 1.5*2.41 = 8.985
# # Lower fence = Q1 - 1.5*IQR = 2.96 - 1.5*2.41 = -0.6555
# # This fence range tells where most of the data exist
# # For founding out outliers we have 2 options either boxplot or standard deviation

# # Now let's calculate the upper and lower fence using methods and functions
# print(df['Profit'].describe())
# q1 = df['Profit'].quantile(0.25)
# q3 = df['Profit'].quantile(0.75)
# iqr = q3 - q1
# lower_fence_profit = q1 - 1.5 * iqr
# upper_fence_profit = q3 + 1.5 * iqr
# print(lower_fence_profit)
# print(upper_fence_profit)
# print()
# print(((df['Profit'] <= upper_fence_profit) & (df['Profit'] >= lower_fence_profit)).sum() / len(df))
# # Output:
# # -39.87499999999999
# # 76.725
# # 0.8548236028723072
# # It shows that 85% of data is in b/w -39.87499999999999 & 76.725

# # In most of the cases boxplot reduces outliners but in cases such as this it gives more outliners than histogram

# plt.hist(df['Profit'], bins=50)
# plt.show()
# profit_2nd_std_left = df['Profit'].mean() - 2 * df['Profit'].std()
# profit_2nd_std_right = df['Profit'].mean() + 2 * df['Profit'].std()
# print(profit_2nd_std_left)
# print(profit_2nd_std_right)
# print()
# print(((df['Profit'] <= profit_2nd_std_right) & (df['Profit'] >= profit_2nd_std_left)).sum()/len(df))
# plt.figure(figsize = (12,6))
# plt.boxplot(df['Quantity'])
# plt.xlabel('Sales')
# plt.ylabel('Frequency')
# plt.title('Sales Distribution')
# plt.show()

df.head()

# #seperate all numerical columns data
df_number = df.select_dtypes(include = 'number')
print(df_number.head())
print(df_number.corr())

sns.heatmap(df_number.corr(), annot=True, fmt='.2f', cmap='coolwarm')
plt.show()
