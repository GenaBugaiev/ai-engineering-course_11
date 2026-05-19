import pandas as pd

df = pd.read_csv("starter/data/transactions.csv")

print(df.head())
print()
print(df.columns.tolist())
print()
print("Rows:", len(df))