# Topic 4: Working with Data Using Pandas and NumPy

import numpy as np
import pandas as pd

print("Working with NumPy and Pandas for data analysis.")

# NumPy Arrays
print("\n--- NumPy Arrays ---")
# Create a simple array
arr = np.array([1, 2, 3, 4, 5])
print(f"NumPy array: {arr}")
print(f"Array type: {type(arr)}")

# Array operations
print(f"Sum: {np.sum(arr)}")
print(f"Mean: {np.mean(arr)}")
print(f"Standard deviation: {np.std(arr)}")

# Create a 2D array
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"2D array:\n{matrix}")
print(f"Shape: {matrix.shape}")

# Pandas DataFrames
print("\n--- Pandas DataFrames ---")
# Create a simple DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [25, 30, 35, 28],
    'City': ['New York', 'London', 'Paris', 'Tokyo'],
    'Salary': [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)
print("DataFrame:")
print(df)

# Basic DataFrame operations
print(f"\nShape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print(f"Data types:\n{df.dtypes}")

# Accessing data
print(f"\nFirst row:\n{df.iloc[0]}")
print(f"Alice's age: {df.loc[0, 'Age']}")

# Filtering data
high_salary = df[df['Salary'] > 55000]
print(f"\nPeople with salary > 55000:\n{high_salary}")

# Adding a new column
df['Experience'] = [2, 5, 8, 3]
print(f"\nDataFrame with Experience column:\n{df}")

# Grouping and aggregation
avg_salary_by_city = df.groupby('City')['Salary'].mean()
print(f"\nAverage salary by city:\n{avg_salary_by_city}")

# Reading from CSV (simulated with a small dataset)
print("\n--- Working with CSV-like data ---")
# In a real scenario, you'd use: df = pd.read_csv('data.csv')
# Here we'll create sample data
sample_data = {
    'Product': ['A', 'B', 'C', 'A', 'B', 'C'],
    'Sales': [100, 150, 200, 120, 180, 220],
    'Month': ['Jan', 'Jan', 'Jan', 'Feb', 'Feb', 'Feb']
}

sales_df = pd.DataFrame(sample_data)
print("Sales data:")
print(sales_df)

# Pivot table
pivot = sales_df.pivot_table(values='Sales', index='Product', columns='Month', aggfunc='sum')
print(f"\nPivot table:\n{pivot}")

print("\nPandas and NumPy basics covered!")