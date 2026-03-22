import pandas as pd

df = pd.read_csv('data/sample_sales_data.csv')
print(df.head())
df['total_amount']=df['price']*df['quantity']
print("\nAfter transformation:\n")
print(df.head())