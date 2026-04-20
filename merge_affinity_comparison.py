"""
Merge affinity_comparison.csv and merged_affinity_TZAB.csv on Entry column
"""
import pandas as pd
from pathlib import Path
import sys
import traceback

def main():
    # File paths
    csv_file1 = Path(r"D:\affinity_comparison.csv")
    csv_file2 = Path(r"C:\Users\alexk\Cursor\snapgene_protein_extractor\merged_affinity_TZAB.csv")
    output_file = Path(r"C:\Users\alexk\Cursor\snapgene_protein_extractor\merged_affinity_comparison_TZAB.csv")
    
    try:
        print("=" * 60)
        print("MERGING FILES ON ENTRY COLUMN")
        print("=" * 60)
        
        # Read first CSV file
        print(f"\nReading CSV 1: {csv_file1.name}")
        if not csv_file1.exists():
            raise FileNotFoundError(f"CSV file not found: {csv_file1}")
        
        df1 = pd.read_csv(csv_file1)
        print(f"  Rows: {len(df1)}, Columns: {len(df1.columns)}")
        print(f"  Columns: {list(df1.columns)[:10]}...")  # Show first 10 columns
        
        # Read second CSV file
        print(f"\nReading CSV 2: {csv_file2.name}")
        if not csv_file2.exists():
            raise FileNotFoundError(f"CSV file not found: {csv_file2}")
        
        df2 = pd.read_csv(csv_file2)
        print(f"  Rows: {len(df2)}, Columns: {len(df2.columns)}")
        print(f"  Columns: {list(df2.columns)[:10]}...")  # Show first 10 columns
        
        # Check for Entry column
        if 'Entry' not in df1.columns:
            print(f"\nERROR: 'Entry' column not found in first CSV file!")
            print(f"Available columns: {list(df1.columns)}")
            return
        
        if 'Entry' not in df2.columns:
            print(f"\nERROR: 'Entry' column not found in second CSV file!")
            print(f"Available columns: {list(df2.columns)}")
            return
        
        # Clean Entry columns
        print("\nCleaning Entry columns...")
        df1['Entry'] = df1['Entry'].astype(str).str.strip()
        df2['Entry'] = df2['Entry'].astype(str).str.strip()
        
        # Remove invalid entries
        df1_clean = df1[(df1['Entry'] != 'nan') & (df1['Entry'] != '')].copy()
        df2_clean = df2[(df2['Entry'] != 'nan') & (df2['Entry'] != '')].copy()
        
        print(f"  CSV 1: {len(df1)} -> {len(df1_clean)} valid entries")
        print(f"  CSV 2: {len(df2)} -> {len(df2_clean)} valid entries")
        
        # Merge
        print("\nMerging files on 'Entry' column...")
        df_merged = pd.merge(
            df1_clean, 
            df2_clean, 
            on='Entry', 
            how='outer', 
            suffixes=('_comparison', '_TZAB')
        )
        
        print(f"  Merged: {len(df_merged)} rows, {len(df_merged.columns)} columns")
        
        # Statistics
        entries1 = set(df1_clean['Entry'])
        entries2 = set(df2_clean['Entry'])
        both = entries1 & entries2
        
        print(f"\nMerge statistics:")
        print(f"  Entries in both files: {len(both)}")
        print(f"  Entries only in affinity_comparison: {len(entries1 - entries2)}")
        print(f"  Entries only in merged_affinity_TZAB: {len(entries2 - entries1)}")
        print(f"  Total unique entries: {len(df_merged)}")
        
        # Show sample of matched entries
        if len(both) > 0:
            print(f"\nSample matched entries (first 5):")
            for entry in list(both)[:5]:
                print(f"  - {entry}")
        
        # Save
        print(f"\nSaving to: {output_file}")
        df_merged.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"SUCCESS! File saved: {output_file}")
        print(f"File size: {output_file.stat().st_size:,} bytes")
        
        # Show column summary
        print(f"\nMerged file columns ({len(df_merged.columns)} total):")
        for i, col in enumerate(df_merged.columns, 1):
            print(f"  {i}. {col}")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()






