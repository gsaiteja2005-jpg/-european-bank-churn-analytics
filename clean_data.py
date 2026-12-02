import pandas as pd

# 1. Load your dataset
df = pd.read_csv("bank_data.csv.csv")
print(f"Loaded {len(df)} customer records!")

# 2. Remove non-analytical columns (CustomerId, Surname, and constant Year)
cols_to_drop = ["CustomerId", "Surname"]
if "Year" in df.columns and df["Year"].nunique() == 1:
  cols_to_drop.append("Year")

df = df.drop(columns=[c for c in cols_to_drop if c in df.columns])

# 3. Create Customer Segments
df["Age_Segment"] = pd.cut(
    df["Age"],
    bins=[0, 29, 45, 60, 120],
    labels=["<30 (Young)", "30-45 (Prime)", "46-60 (Pre-Retire)", "60+ (Senior)"],
)

df["Credit_Band"] = pd.cut(
    df["CreditScore"],
    bins=[0, 579, 669, 900],
    labels=["Low (<580)", "Medium (580-669)", "High (670+)"],
)

df["Tenure_Group"] = pd.cut(
    df["Tenure"],
    bins=[-1, 2, 6, 15],
    labels=["New (0-2 yrs)", "Mid-Term (3-6 yrs)", "Long-Term (7+ yrs)"],
)

df["Balance_Segment"] = pd.cut(
    df["Balance"],
    bins=[-1, 0, 100000, 1000000],
    labels=["Zero Balance", "Low-Mid Balance", "High Balance (>100k)"],
)

# 4. Save the cleaned & segmented dataset
df.to_csv("cleaned_bank_data.csv", index=False)
print("✅ Success! Cleaned file saved as cleaned_bank_data.csv")


