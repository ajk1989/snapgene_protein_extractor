"""
Merge CSV and Excel files on Sequence column
Simple version with explicit output
"""
import pandas as pd
from pathlib import Path
import sys
import traceback

def main():
    # File paths
    csv_file = Path(r"C:\Users\alexk\Cursor\snapgene_protein_extractor\TZAB_MetEng_proteins.csv")
    excel_file = Path(r"C:\Users\alexk\OneDrive\Desktop\TZ candidates.xlsx")
    output_file = Path(r"C:\Users\alexk\Cursor\snapgene_protein_extractor\merged_TZAB_candidates.csv")
    
    try:
        print("=" * 60)
        print("MERGING FILES ON SEQUENCE COLUMN")
        print("=" * 60)
        
        # Read CSV file
        print(f"\nReading CSV: {csv_file.name}")
        if not csv_file.exists():
            raise FileNotFoundError(f"CSV file not found: {csv_file}")
        
        df_csv = pd.read_csv(csv_file)
        print(f"  Rows: {len(df_csv)}, Columns: {list(df_csv.columns)}")
        
        # Read Excel file
        print(f"\nReading Excel: {excel_file.name}")
        if not excel_file.exists():
            raise FileNotFoundError(f"Excel file not found: {excel_file}")
        
        df_excel = pd.read_excel(excel_file)
        print(f"  Rows: {len(df_excel)}, Columns: {list(df_excel.columns)}")
        
        # Check for Sequence column
        if 'Sequence' not in df_excel.columns:
            print(f"\nERROR: 'Sequence' column not found in Excel file!")
            print(f"Available columns: {list(df_excel.columns)}")
            return
        
        # Map CSV protein_sequence to Sequence if needed
        if 'Sequence' not in df_csv.columns:
            if 'protein_sequence' in df_csv.columns:
                print("\nMapping 'protein_sequence' to 'Sequence' in CSV")
                df_csv = df_csv.rename(columns={'protein_sequence': 'Sequence'})
            else:
                print(f"\nERROR: No sequence column found in CSV!")
                print(f"Available columns: {list(df_csv.columns)}")
                return
        
        # Clean sequences
        print("\nCleaning sequence columns...")
        df_csv['Sequence'] = df_csv['Sequence'].astype(str).str.strip()
        df_excel['Sequence'] = df_excel['Sequence'].astype(str).str.strip()
        
        # Remove invalid sequences
        df_csv = df_csv[(df_csv['Sequence'] != 'nan') & (df_csv['Sequence'] != '')].copy()
        df_excel = df_excel[(df_excel['Sequence'] != 'nan') & (df_excel['Sequence'] != '')].copy()
        
        print(f"  CSV: {len(df_csv)} valid sequences")
        print(f"  Excel: {len(df_excel)} valid sequences")
        
        # Merge
        print("\nMerging files...")
        df_merged = pd.merge(
            df_csv, 
            df_excel, 
            on='Sequence', 
            how='outer', 
            suffixes=('_csv', '_excel')
        )
        
        print(f"  Merged: {len(df_merged)} rows, {len(df_merged.columns)} columns")
        
        # Statistics
        csv_seqs = set(df_csv['Sequence'])
        excel_seqs = set(df_excel['Sequence'])
        both = csv_seqs & excel_seqs
        
        print(f"\nStatistics:")
        print(f"  Matched sequences: {len(both)}")
        print(f"  CSV only: {len(csv_seqs - excel_seqs)}")
        print(f"  Excel only: {len(excel_seqs - csv_seqs)}")
        
        # Save
        print(f"\nSaving to: {output_file}")
        df_merged.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"SUCCESS! File saved: {output_file}")
        print(f"File size: {output_file.stat().st_size:,} bytes")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()







