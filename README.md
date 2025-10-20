# 🧹 Task 1 – Data Cleaning and Pre-processing

### Objective
Clean and prepare the Netflix dataset by handling missing values, duplicates, inconsistent text, and formats.

### Tools Used
Python (Pandas)

### Steps Performed
1. Loaded dataset and inspected data types using `.info()`.
2. Handled missing values using `.fillna()` and forward/backward fill.
3. Removed duplicates using `.drop_duplicates()`.
4. Standardized text casing and trimmed spaces.
5. Converted date columns to proper datetime format.
6. Renamed columns to lowercase with underscores.
7. Verified numeric columns and corrected data types.
8. Exported final file as `cleaned_data.csv`.

### Output Files
- `data.csv` — Raw dataset  
- `cleaned_data.csv` — Cleaned dataset  
- `clean_data.py` — Python script  
- `README.md` — Summary of process

### Learning Outcome
- Learned to identify and fix missing data, duplicates, and inconsistent formats.  
- Practiced Pandas operations for real-world data preprocessing.  
- Produced a dataset ready for analysis or modeling.