import pandas as pd
import sqlite3

# Load data
df = pd.read_csv('data/sample_sales_data.csv')

# Add transformation
df['total_amount'] = df['price'] * df['quantity']

# Create DB connection
conn = sqlite3.connect('sales.db')

# Load into DB
df.to_sql('sales', conn, if_exists='replace', index=False)

print(" Data loaded into SQLite database!")

# Run a sample query
query = "SELECT * FROM sales LIMIT 5"
result = pd.read_sql(query, conn)

# Total revenue
query1 = "SELECT SUM(total_amount) as total_revenue FROM sales"
print(pd.read_sql(query1, conn))

# Top products
query2 = """
SELECT product, SUM(total_amount) as revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
"""
print(pd.read_sql(query2, conn))

# Revenue by region
query3 = """
SELECT region, SUM(total_amount) as revenue
FROM sales
GROUP BY region
"""
print(pd.read_sql(query3, conn))

print(result)