"""
Extract proteins with explicit output and error handling
"""
import sys
import traceback
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    from extract_proteins import extract_proteins_from_directory
    
    source_dir = Path(r"C:\Users\alexk\ACIES BIO d.o.o\Alex' Personal Space - Documents\MetEng\TZAB")
    output_file = Path(r"C:\Users\alexk\Cursor\snapgene_protein_extractor\TZAB_MetEng_proteins.csv")
    
    print("=" * 60)
    print("PROTEIN EXTRACTION SCRIPT")
    print("=" * 60)
    print(f"Source directory: {source_dir}")
    print(f"Source exists: {source_dir.exists()}")
    print(f"Output file: {output_file}")
    print(f"Output directory exists: {output_file.parent.exists()}")
    print("=" * 60)
    print()
    
    if not source_dir.exists():
        print(f"ERROR: Source directory does not exist!")
        sys.exit(1)
    
    print("Starting extraction...")
    print()
    
    results = extract_proteins_from_directory(source_dir, output_file)
    
    print()
    print("=" * 60)
    print(f"Extraction completed!")
    print(f"Total proteins extracted: {len(results)}")
    
    if output_file.exists():
        print(f"SUCCESS: File created at {output_file}")
        print(f"File size: {output_file.stat().st_size:,} bytes")
    else:
        print(f"ERROR: File was not created at {output_file}")
    
except Exception as e:
    print()
    print("=" * 60)
    print("ERROR OCCURRED:")
    print("=" * 60)
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    print()
    print("Full traceback:")
    traceback.print_exc()
    sys.exit(1)







