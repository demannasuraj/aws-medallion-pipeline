import pandas as pd

df = pd.read_csv("../data/employees.csv")

print("Original Data:")
print(df)

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df["emp_name"] = df["emp_name"].fillna("Unknown")
df["department"] = df["department"].fillna("Not Assigned")

# Save cleaned data
df.to_csv("../data/employees_cleaned.csv", index=False)

print("Cleaned Data:")
print(df)