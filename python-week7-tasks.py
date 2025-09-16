#TASK ONE
# Import necessary libraries
import pandas as pd
# Load the CSV file (make sure to use raw string or escape backslashes properly)
file_path = r"C:\Users\AMAH A. DANDISON\Desktop\Python Assignment\Python-Week7 -Sales_Transactions_Dataset_Weekly.CSV"
df = pd.read_csv(file_path)
# Display the first 5 rows of the dataset
print("First 5 rows of the dataset:")
print(df.head())
# Display structure of the dataset
print("\nDataset Information:")
print(df.info())
# Check for missing values
print("\nMissing Values in Each Column:")
print(df.isnull().sum())


# Optionally clean the data (fill or drop missing values)
# For example, if you want to drop rows with any missing values:
df_cleaned = df.dropna()
# OR to fill missing values with 0 (if appropriate):
# df_cleaned = df.fillna(0)
# Confirm missing values are handled
print("\nMissing Values After Cleaning:")
print(df_cleaned.isnull().sum())


🧼 Notes on Cleaning:
If the dataset has just a few missing rows, dropna() is a good quick fix.
If the missing values are in numerical columns and should be zero or average, use fillna().
Always choose a method that makes sense for your specific dataset context.
Once you've run this, you'll be able to proceed to Task 2: Data Analysis and Task 3: Visualization.


#Task 2: Basic Data Analysis
# Step 1: Compute Basic Statistics
#Use the .describe() method to summarize numerical columns:
# Basic statistics of numerical columns
print("Basic Statistics of Numerical Columns:")
print(df_cleaned.describe())

#Step 2: Perform Grouping on a Categorical Column
Your dataset likely contains a categorical column such as Product_Code, Region, or Store (names might vary). Let's assume you want to group by Product_Code and compute the mean sales per week.
If you're unsure of the column names, first list them:
print("Column Names:")
print(df_cleaned.columns)

#Then choose a categorical column and analyze it:
# Example: Group by 'Product_Code' and calculate the mean for each product
grouped_data = df_cleaned.groupby('Product_Code').mean(numeric_only=True)
print("\nAverage Weekly Sales by Product:")
print(grouped_data)

#Replace 'Product_Code' with the actual column name if different.

#Step 3: Identify Patterns or Interesting Findings
After grouping and reviewing .describe(), observe patterns such as:
Which product has the highest average sales?

#Example (markdown-style for Jupyter notebook or add as comments in script):
## Findings:
- Most products have average weekly sales between 100 and 500 units.
- Product `P123` has the highest average sales (~1200 units per week).
- Some products have consistently low sales, which may indicate underperformance or seasonal relevance.



#Full Code Snippet (Combined for Task 2)
# Basic statistics
print("Basic Statistics of Numerical Columns:")
print(df_cleaned.describe())


# View column names
print("\nColumn Names:")
print(df_cleaned.columns)


# Group by a categorical column (example: Product_Code)
grouped_data = df_cleaned.groupby('Product_Code').mean(numeric_only=True)
print("\nAverage Weekly Sales by Product:")
print(grouped_data)
# Optional: Sort and find top-performing product
top_products = grouped_data.sort_values(by='W0', ascending=False)  # Assuming 'W0' is a week column
print("\nTop Products by Sales in Week 0:")
print(top_products.head())


#Task 3
# Task 3: Data Visualization
#We'll assume:

#📈 1. Line Chart — Sales Trend Over Time (Weekly)
import matplotlib.pyplot as plt


# Transpose the data to get weekly sales trend for a product
weekly_sales = df_cleaned.loc[df_cleaned['Product_Code'] == 'Product_1']  # Replace with actual product code
weekly_sales = weekly_sales.loc[:, 'W0':'W50'].T  # Adjust range based on actual weeks
weekly_sales.columns = ['Sales']


plt.figure(figsize=(10, 5))
plt.plot(weekly_sales.index, weekly_sales['Sales'], marker='o')
plt.title('Weekly Sales Trend for Product_1')
plt.xlabel('Week')
plt.ylabel('Sales Units')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


🔁 Replace 'Product_1' with a real product code from your dataset.

📊 2. Bar Chart — Average Weekly Sales per Product
# Calculate mean weekly sales per product
avg_sales_per_product = df_cleaned.loc[:, 'W0':'W50'].mean(axis=1)
df_cleaned['Avg_Weekly_Sales'] = avg_sales_per_product


plt.figure(figsize=(12, 6))
top10 = df_cleaned.sort_values(by='Avg_Weekly_Sales', ascending=False).head(10)
plt.bar(top10['Product_Code'], top10['Avg_Weekly_Sales'], color='skyblue')
plt.title('Top 10 Products by Average Weekly Sales')
plt.xlabel('Product Code')
plt.ylabel('Average Weekly Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



#📉 3. Histogram — Distribution of Average Weekly Sales
plt.figure(figsize=(8, 5))
plt.hist(df_cleaned['Avg_Weekly_Sales'], bins=20, color='orange', edgecolor='black')
plt.title('Distribution of Average Weekly Sales')
plt.xlabel('Average Weekly Sales')
plt.ylabel('Frequency')
plt.grid(axis='y')
plt.tight_layout()
plt.show()
