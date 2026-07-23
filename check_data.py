import pandas as pd

df = pd.read_csv("dataset/Sleep_health_and_lifestyle_dataset.csv")

print("First 5 Rows:")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())