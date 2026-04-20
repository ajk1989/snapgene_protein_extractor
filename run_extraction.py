"""
Wrapper script to run extraction and show output
"""
import sys
from pathlib import Path
from extract_proteins import extract_proteins_from_directory

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python run_extraction.py <directory> [output_file]")
        sys.exit(1)
    
    source_dir = Path(sys.argv[1])
    output_file = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    
    if not source_dir.exists():
        print(f"Error: Directory does not exist: {source_dir}")
        sys.exit(1)
    
    print(f"Extracting from: {source_dir}")
    print("=" * 60)
    
    try:
        results = extract_proteins_from_directory(source_dir, output_file)
        print(f"\nExtraction complete! Found {len(results)} proteins.")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)







