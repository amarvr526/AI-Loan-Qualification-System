import pandas as pd

# Read leads from CSV
df = pd.read_csv("leads.csv")

# Select the first lead
lead = df.iloc[0]

print("Calling lead...")
print("Name:", lead["name"])
print("Phone:", lead["phone"])
print("Loan Type:", lead["loan_type"])