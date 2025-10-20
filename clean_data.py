# clean_data.py
import pandas as pd

# 1. Load dataset
df = pd.read_csv("data.csv")

# 2. Inspect data
print("Initial shape:", df.shape)
print(df.info())
print(df.head())

# 3. Handle missing values
df = df.drop_duplicates()
df = df.fillna(method='ffill').fillna(method='bfill')

# 4. Standardize text
for col in df.select_dtypes(include='object'):
    df[col] = df[col].astype(str).str.strip().str.title()

# 5. Convert date columns
for col in df.columns:
    if 'date' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce')

# 6. Rename columns (clean format)
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

# 7. Fix numeric columns if present
for c in df.columns:
    if 'duration' in c or 'age' in c or 'rating' in c:
        df[c] = pd.to_numeric(df[c], errors='coerce')

# 8. Save cleaned data
df.to_csv("cleaned_data.csv", index=False)
print("✅ Cleaning complete! Saved as cleaned_data.csv")