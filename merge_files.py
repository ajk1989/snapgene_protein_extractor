"""
Merge CSV and Excel files on Sequence column
"""
import pandas as pd
from pathlib import Path
import sys

# File paths
csv_file = Path(r"C:\Users\alexk\Cursor\snapgene_protein_extractor\TZAB_MetEng_proteins.csv")
excel_file = Path(r"C:\Users\alexk\OneDrive\Desktop\TZ candidates.xlsx")
output_file = Path(r"C:\Users\alexk\Cursor\snapgene_protein_extractor\merged_TZAB_candidates.csv")

print("=" * 60)
print("FILE MERGE SCRIPT")
print("=" * 60)

# Read CSV file
print(f"\n1. Reading CSV file: {csv_file}")
if not csv_file.exists():
    print(f"ERROR: CSV file not found!")
    sys.exit(1)

df_csv = pd.read_csv(csv_file)
print(f"   Rows: {len(df_csv)}, Columns: {len(df_csv.columns)}")
print(f"   Columns: {list(df_csv.columns)}")
print(f"\n   First few rows:")
print(df_csv.head(3))

# Read Excel file
print(f"\n2. Reading Excel file: {excel_file}")
if not excel_file.exists():
    print(f"ERROR: Excel file not found!")
    sys.exit(1)

df_excel = pd.read_excel(excel_file)
print(f"   Rows: {len(df_excel)}, Columns: {len(df_excel.columns)}")
print(f"   Columns: {list(df_excel.columns)}")
print(f"\n   First few rows:")
print(df_excel.head(3))

# Check for Sequence column in both files
print("\n" + "=" * 60)
print("CHECKING FOR 'Sequence' COLUMN")
print("=" * 60)

# In CSV, the sequence might be in 'protein_sequence' column
# Let's check what the user wants - they said "Sequence" column
# We need to identify which column in CSV corresponds to "Sequence"

csv_has_sequence = 'Sequence' in df_csv.columns
excel_has_sequence = 'Sequence' in df_excel.columns

print(f"CSV has 'Sequence' column: {csv_has_sequence}")
print(f"Excel has 'Sequence' column: {excel_has_sequence}")

if not excel_has_sequence:
    print(f"\nERROR: 'Sequence' column not found in Excel file!")
    print(f"Available columns in Excel: {list(df_excel.columns)}")
    sys.exit(1)

# Check if CSV has protein_sequence that should match Sequence
if not csv_has_sequence and 'protein_sequence' in df_csv.columns:
    print(f"\nNote: CSV has 'protein_sequence' column, renaming to 'Sequence' for merge")
    df_csv = df_csv.rename(columns={'protein_sequence': 'Sequence'})
    csv_has_sequence = True

if not csv_has_sequence:
    print(f"\nERROR: 'Sequence' column not found in CSV file!")
    print(f"Available columns in CSV: {list(df_csv.columns)}")
    print(f"\nPossible matches:")
    if 'protein_sequence' in df_csv.columns:
        print("  - 'protein_sequence' (protein sequences)")
    if 'dna_sequence' in df_csv.columns:
        print("  - 'dna_sequence' (DNA sequences)")
    sys.exit(1)

# Clean Sequence columns (remove whitespace, handle NaN)
print("\n" + "=" * 60)
print("CLEANING SEQUENCE COLUMNS")
print("=" * 60)

df_csv['Sequence'] = df_csv['Sequence'].astype(str).str.strip()
df_excel['Sequence'] = df_excel['Sequence'].astype(str).str.strip()

# Remove rows where Sequence is 'nan' or empty
df_csv_clean = df_csv[df_csv['Sequence'] != 'nan'].copy()
df_csv_clean = df_csv_clean[df_csv_clean['Sequence'] != ''].copy()
df_excel_clean = df_excel[df_excel['Sequence'] != 'nan'].copy()
df_excel_clean = df_excel_clean[df_excel_clean['Sequence'] != ''].copy()

print(f"CSV: {len(df_csv)} -> {len(df_csv_clean)} rows after cleaning")
print(f"Excel: {len(df_excel)} -> {len(df_excel_clean)} rows after cleaning")

# Perform merge
print("\n" + "=" * 60)
print("MERGING FILES")
print("=" * 60)

# Use outer join to keep all rows from both files
df_merged = pd.merge(
    df_csv_clean, 
    df_excel_clean, 
    on='Sequence', 
    how='outer', 
    suffixes=('_csv', '_excel')
)

print(f"Merged dataframe: {len(df_merged)} rows, {len(df_merged.columns)} columns")

# Statistics
csv_sequences = set(df_csv_clean['Sequence'])
excel_sequences = set(df_excel_clean['Sequence'])
both = csv_sequences & excel_sequences
csv_only = csv_sequences - excel_sequences
excel_only = excel_sequences - csv_sequences

print(f"\nMerge statistics:")
print(f"  Sequences in both files: {len(both)}")
print(f"  Sequences only in CSV: {len(csv_only)}")
print(f"  Sequences only in Excel: {len(excel_only)}")
print(f"  Total unique sequences: {len(df_merged)}")

# Save merged file
print(f"\n" + "=" * 60)
print(f"Saving merged file to: {output_file}")
df_merged.to_csv(output_file, index=False, encoding='utf-8-sig')
print(f"File saved successfully!")
print(f"Output file size: {output_file.stat().st_size:,} bytes")

print("\n" + "=" * 60)
print("MERGE COMPLETE!")
print("=" * 60)







