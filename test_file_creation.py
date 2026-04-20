"""Test script to verify file creation and show output"""
import os
from pathlib import Path
from extract_proteins import extract_proteins_from_directory

# Get the directory
source_dir = Path(r"C:\Users\alexk\ACIES BIO d.o.o\Alex' Personal Space - Documents\MetEng\TZAB")
output_file = Path("TZAB_MetEng_proteins.csv")

print(f"Current working directory: {os.getcwd()}")
print(f"Source directory: {source_dir}")
print(f"Source exists: {source_dir.exists()}")
print(f"Output file will be: {output_file.absolute()}")
print("=" * 60)

try:
    results = extract_proteins_from_directory(source_dir, output_file)
    print(f"\nExtraction complete!")
    print(f"Total proteins: {len(results)}")
    
    if output_file.exists():
        print(f"\nFile created successfully at: {output_file.absolute()}")
        print(f"File size: {output_file.stat().st_size} bytes")
    else:
        print(f"\nERROR: File was not created at: {output_file.absolute()}")
        
except Exception as e:
    print(f"Error occurred: {e}")
    import traceback
    traceback.print_exc()







