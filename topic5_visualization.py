# Topic 5: Data Visualization and Basic Data Analysis

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

print("Creating visualizations and performing basic data analysis.")

# Sample data for visualization
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [1000, 1200, 900, 1500, 1800, 1600]
expenses = [800, 900, 700, 1100, 1300, 1200]

# Line plot
plt.figure(figsize=(10, 6))
plt.plot(months, sales, marker='o', label='Sales', color='blue')
plt.plot(months, expenses, marker='s', label='Expenses', color='red')
plt.title('Monthly Sales and Expenses')
plt.xlabel('Month')
plt.ylabel('Amount ($)')
plt.legend()
plt.grid(True)
plt.show()

# Bar chart
plt.figure(figsize=(8, 5))
x = np.arange(len(months))
width = 0.35
plt.bar(x - width/2, sales, width, label='Sales', color='green')
plt.bar(x + width/2, expenses, width, label='Expenses', color='orange')
plt.xlabel('Month')
plt.ylabel('Amount ($)')
plt.title('Sales vs Expenses by Month')
plt.xticks(x, months)
plt.legend()
plt.show()

# Pie chart
categories = ['Electronics', 'Clothing', 'Books', 'Home', 'Sports']
market_share = [35, 25, 15, 15, 10]

plt.figure(figsize=(8, 8))
plt.pie(market_share, labels=categories, autopct='%1.1f%%', startangle=90)
plt.title('Market Share by Category')
plt.axis('equal')
plt.show()

# Scatter plot
np.random.seed(42)
x_data = np.random.randn(50)
y_data = 2 * x_data + np.random.randn(50)

plt.figure(figsize=(8, 6))
plt.scatter(x_data, y_data, alpha=0.7, color='purple')
plt.title('Scatter Plot Example')
plt.xlabel('X values')
plt.ylabel('Y values')
plt.grid(True)
plt.show()

# Basic data analysis with visualization
print("\n--- Basic Data Analysis ---")

# Create a DataFrame for analysis
data = {
    'Product': ['A', 'B', 'C', 'D', 'E'] * 4,
    'Region': ['North', 'South', 'East', 'West'] * 5,
    'Sales': np.random.randint(100, 1000, 20),
    'Profit': np.random.randint(10, 200, 20)
}

df = pd.DataFrame(data)
print("Sample dataset:")
print(df.head())

# Summary statistics
print(f"\nSummary statistics:\n{df.describe()}")

# Correlation
correlation = df[['Sales', 'Profit']].corr()
print(f"\nCorrelation between Sales and Profit:\n{correlation}")

# Group by analysis
region_sales = df.groupby('Region')['Sales'].sum()
print(f"\nTotal sales by region:\n{region_sales}")

# Visualization of group by
plt.figure(figsize=(8, 5))
region_sales.plot(kind='bar', color='skyblue')
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.show()

# Histogram
plt.figure(figsize=(8, 6))
plt.hist(df['Sales'], bins=10, edgecolor='black', alpha=0.7)
plt.title('Distribution of Sales')
plt.xlabel('Sales Amount')
plt.ylabel('Frequency')
plt.show()

print("Data visualization and basic analysis complete!")