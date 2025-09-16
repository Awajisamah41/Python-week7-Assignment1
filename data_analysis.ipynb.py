Assignment Guide: Data Analysis and Visualization using Pandas & Matplotlib

#🔧 1. Setup & Data Loading
import pandas as pd
import matplotlib.pyplot as plt
# Load dataset (example: CSV file)
df = pd.read_csv('Sales_Transactions_Dataset_Weekly.csv')
# Display first few rows
df.head()



#🔍 2. Data Exploration
# Shape of the dataset
print("Dataset shape:", df.shape)
# Summary statistics
print(df.describe())
# Info on data types and missing values
df.info()
# Check for missing values
print(df.isnull().sum())



#📊 3. Basic Data Analysis
You can include some of the following depending on your dataset:
# Example: Value counts for a categorical column
print(df['CategoryColumn'].value_counts())
# Example: Mean of a numerical column grouped by category
print(df.groupby('CategoryColumn')['NumericalColumn'].mean())



#📈 4 Data Visualization
# Histogram
df['NumericalColumn'].hist(bins=20)
plt.title('Distribution of NumericalColumn')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()



