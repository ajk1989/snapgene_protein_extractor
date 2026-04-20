# SnapGene Protein Extractor

This project extracts protein sequences from SnapGene .dna files located in a directory and its subdirectories.

## Setup

### Option 1: Using Python venv (Recommended)

1. Navigate to the project directory:
   ```powershell
   cd C:\Users\alexk\Cursor\snapgene_protein_extractor
   ```

2. Create the virtual environment:
   ```powershell
   python -m venv snapgene_env
   ```

3. Activate the virtual environment:
   ```powershell
   .\snapgene_env\Scripts\Activate.ps1
   ```
   
   If you get an execution policy error, run:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```
   Then try activating again.

4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

### Option 2: Using Conda

If you prefer using conda (since you're in a conda base environment):

1. Create conda environment:
   ```powershell
   conda create -n snapgene_env python=3.10 -y
   ```

2. Activate the environment:
   ```powershell
   conda activate snapgene_env
   ```

3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

### Quick Setup Script

You can also run the setup script:
```powershell
.\setup_env.ps1
```

## Usage

Run the extraction script:

```powershell
python extract_proteins.py "C:\Users\alexk\ACIES BIO d.o.o\Department of Genetics - Documents\SnapGene Collections\BSUBTILIS\DNA Files\TZAB\Constructs\Plasmids\pBSO"
```

Or specify an output file:

```powershell
python extract_proteins.py "C:\Users\alexk\ACIES BIO d.o.o\Department of Genetics - Documents\SnapGene Collections\BSUBTILIS\DNA Files\TZAB\Constructs\Plasmids\pBSO" -o output.csv
```

## Output

The script will:
- Recursively search for all `.dna` files in the specified directory
- Extract protein sequences from each file
- Write all data to a CSV file (default: `extracted_proteins_YYYYMMDD_HHMMSS.csv`)

### CSV Columns

The output CSV file contains the following columns:

1. **name** - Protein name/identifier (from label, gene, product, or protein_id)
2. **protein_sequence** - Translated amino acid sequence
3. **dna_sequence** - Coding sequence (CDS) DNA sequence
4. **plasmid** - Source plasmid filename (without .dna extension)
5. **annotations** - Additional annotations from feature qualifiers (semicolon-separated)

## Notes

The script uses the `snapgene_reader` library to parse SnapGene .dna files and extract:
- CDS (Coding Sequence) features
- Protein translations from CDS sequences
- Feature annotations and qualifiers

All protein sequences are extracted from CDS features and translated using the standard genetic code.

