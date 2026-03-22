import pandas as pd

# Load data
df = pd.read_csv('data/sample_sales_data.csv')

# Add total
df['total_amount'] = df['price'] * df['quantity']

def answer_question(question):
    question = question.lower()

    if "total revenue" in question:
        return f"Total revenue is {df['total_amount'].sum()}"

    elif "top product" in question:
        top = df.groupby('product')['total_amount'].sum().idxmax()
        return f"Top product is {top}"

    elif "region" in question:
        region = df.groupby('region')['total_amount'].sum().idxmax()
        return f"Top region is {region}"

    else:
        return "Sorry, I can answer only basic questions for now."

# Test
while True:
    q = input("Ask a question: ")
    print(answer_question(q))