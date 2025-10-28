import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('cleaned_sales.csv')

# Plot total sales per category
plt.figure(figsize=(8,6))
sns.barplot(x='category', y='total_sales', data=df, estimator=sum)
plt.title('💰 Total Sales by Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.savefig('total_sales_by_category.png')
plt.show()

# Plot average price per product
plt.figure(figsize=(8,6))
sns.boxplot(x='category', y='price', data=df)
plt.title('📊 Price Distribution by Category')
plt.savefig('price_distribution_by_category.png')
plt.show()
