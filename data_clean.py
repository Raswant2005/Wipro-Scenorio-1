import pandas as pd

# Load the raw data
df = pd.read_csv('/var/lib/mysql-files/sample.csv')

print("📦 Original Data:")
print(df.head(), "\n")

# Handle missing and inconsistent data
df['price'] = pd.to_numeric(df['price'], errors='coerce').fillna(0)
df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce').fillna(0)
df['category'] = df['category'].fillna('Unknown').str.title()

# Remove duplicates
df.drop_duplicates(inplace=True)

# Add a new column for total sales
df['total_sales'] = df['price'] * df['quantity']

# Save cleaned data
df.to_csv('cleaned_sales.csv', index=False)

# Generate a simple text summary
summary = df.groupby('category')['total_sales'].sum().sort_values(ascending=False)

with open('summary_report.txt', 'w') as f:
    f.write("🧾 SALES SUMMARY BY CATEGORY\n\n")
    f.write(summary.to_string())
    f.write("\n\n✅ Data cleaned and summary generated successfully!")

print("✅ Data cleaned and 'summary_report.txt' created.")
