"""
Extract protein sequences from SnapGene .dna files.

This script recursively searches through a directory for .dna files,
parses them using snapgene_reader, and extracts protein sequences into CSV format.
"""

from snapgene_reader import snapgene_file_to_seqrecord
from Bio.Seq import Seq
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import argparse
from datetime import datetime
import csv


def get_qualifier_value(qualifiers, key):
    """Safely get qualifier value, handling both list and string types"""
    if key not in qualifiers:
        return None
    value = qualifiers[key]
    if isinstance(value, list):
        return value[0] if value else None
    return value


def collect_annotations(feature) -> str:
    """Collect all relevant annotations from feature qualifiers"""
    annotations = []
    
    # Collect various qualifiers as annotations
    annotation_keys = ['product', 'note', 'function', 'gene_synonym', 
                      'db_xref', 'protein_id', 'codon_start', 'transl_table']
    
    for key in annotation_keys:
        if key in feature.qualifiers:
            value = get_qualifier_value(feature.qualifiers, key)
            if value:
                # Filter out color codes and vntifkey entries
                if isinstance(value, str):
                    if not value.startswith("/") and not value.startswith("color:"):
                        annotations.append(f"{key}={value}")
                elif isinstance(value, list):
                    for v in value:
                        if isinstance(v, str) and not v.startswith("/") and not v.startswith("color:"):
                            annotations.append(f"{key}={v}")
    
    # Also collect all note entries
    if "note" in feature.qualifiers:
        notes = feature.qualifiers["note"]
        if isinstance(notes, list):
            for note in notes:
                if isinstance(note, str) and not note.startswith("/") and not note.startswith("color:"):
                    if f"note={note}" not in annotations:
                        annotations.append(f"note={note}")
        elif isinstance(notes, str) and not notes.startswith("/") and not notes.startswith("color:"):
            if f"note={notes}" not in annotations:
                annotations.append(f"note={notes}")
    
    return "; ".join(annotations) if annotations else ""


def parse_snapgene_dna(dna_file: Path) -> List[Dict[str, str]]:
    """
    Parse a SnapGene .dna file and extract protein information.
    
    Uses the snapgene_reader library to parse the file and extract
    coding sequences (CDS), then translates them to protein sequences.
    
    Parameters
    ----------
    dna_file : Path
        Path to the .dna file
        
    Returns
    -------
    List[Dict[str, str]]
        List of dictionaries containing protein information:
        - name: protein name/ID
        - protein_sequence: translated protein sequence
        - dna_sequence: CDS DNA sequence
        - annotations: collected annotations
    """
    proteins = []
    
    try:
        # Parse the SnapGene file using snapgene_reader
        seq_record = snapgene_file_to_seqrecord(str(dna_file))
        
        # Iterate over features to find CDS (coding sequences)
        for feature in seq_record.features:
            if feature.type == "CDS":
                # Extract the nucleotide sequence of the CDS
                cds_seq = feature.extract(seq_record.seq)
                dna_sequence = str(cds_seq)
                
                # Translate the CDS to a protein sequence
                # to_stop=True stops at the first stop codon
                protein_seq = cds_seq.translate(to_stop=True)
                protein_sequence = str(protein_seq)
                
                # Get protein identifier from feature qualifiers
                protein_id = (get_qualifier_value(feature.qualifiers, "label") or
                             get_qualifier_value(feature.qualifiers, "gene") or
                             get_qualifier_value(feature.qualifiers, "product") or
                             get_qualifier_value(feature.qualifiers, "protein_id") or
                             f"protein_{len(proteins) + 1}")
                
                # Collect annotations
                annotations = collect_annotations(feature)
                
                # Store protein information
                proteins.append({
                    'name': protein_id,
                    'protein_sequence': protein_sequence,
                    'dna_sequence': dna_sequence,
                    'annotations': annotations
                })
        
        # If no CDS features found, check for other protein-related features
        if not proteins:
            for feature in seq_record.features:
                if feature.type in ["protein", "polypeptide"]:
                    # Try to extract protein sequence directly
                    if hasattr(feature, 'qualifiers') and 'translation' in feature.qualifiers:
                        protein_seq = get_qualifier_value(feature.qualifiers, 'translation')
                        if protein_seq:
                            protein_id = (get_qualifier_value(feature.qualifiers, "protein_id") or
                                        get_qualifier_value(feature.qualifiers, "gene") or
                                        "unknown_protein")
                            annotations = collect_annotations(feature)
                            
                            # Try to get DNA sequence if available
                            dna_sequence = ""
                            if hasattr(feature, 'location'):
                                try:
                                    dna_seq = feature.extract(seq_record.seq)
                                    dna_sequence = str(dna_seq)
                                except:
                                    pass
                            
                            proteins.append({
                                'name': protein_id,
                                'protein_sequence': protein_seq,
                                'dna_sequence': dna_sequence,
                                'annotations': annotations
                            })
        
    except Exception as e:
        print(f"Error processing {dna_file}: {e}")
        import traceback
        traceback.print_exc()
    
    return proteins


def find_dna_files(directory: Path) -> List[Path]:
    """
    Recursively find all .dna files in a directory.
    
    Parameters
    ----------
    directory : Path
        Root directory to search
        
    Returns
    -------
    List[Path]
        List of paths to .dna files
    """
    return list(directory.rglob("*.dna"))


def extract_proteins_from_directory(
    source_dir: Path,
    output_file: Optional[Path] = None
) -> List[Dict[str, str]]:
    """
    Extract all protein sequences from .dna files in a directory.
    
    Parameters
    ----------
    source_dir : Path
        Directory containing .dna files
    output_file : Path, optional
        Path to output CSV file. If None, auto-generates name.
        
    Returns
    -------
    List[Dict[str, str]]
        List of all protein records with their information
    """
    dna_files = find_dna_files(source_dir)
    
    if not dna_files:
        print(f"No .dna files found in {source_dir}")
        return []
    
    print(f"Found {len(dna_files)} .dna file(s)")
    
    all_proteins = []
    
    for dna_file in dna_files:
        print(f"\nProcessing: {dna_file.name}")
        proteins = parse_snapgene_dna(dna_file)
        
        if proteins:
            # Add plasmid name to each protein record
            plasmid_name = dna_file.stem  # Filename without extension
            for protein in proteins:
                protein['plasmid'] = plasmid_name
                all_proteins.append(protein)
            print(f"  Found {len(proteins)} protein sequence(s)")
        else:
            print(f"  No protein sequences found")
    
    print(f"\nTotal proteins extracted: {len(all_proteins)}")
    
    # Write to CSV file
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = Path(f"extracted_proteins_{timestamp}.csv")
    else:
        # Ensure output_file is a Path object and resolve to absolute path
        output_file = Path(output_file)
        if not output_file.is_absolute():
            # If relative path, make it relative to current working directory
            output_file = Path.cwd() / output_file
    
    write_csv(all_proteins, output_file)
    
    return all_proteins


def write_csv(proteins: List[Dict[str, str]], output_file: Path):
    """
    Write protein sequences to a CSV file.
    
    Parameters
    ----------
    proteins : List[Dict[str, str]]
        List of protein records with columns: name, protein_sequence, 
        dna_sequence, plasmid, annotations
    output_file : Path
        Output CSV file path
    """
    if not proteins:
        print("No proteins to write.")
        return
    
    # Ensure parent directory exists
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Define column order
    fieldnames = ['name', 'protein_sequence', 'dna_sequence', 'plasmid', 'annotations']
    
    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            
            for protein in proteins:
                writer.writerow(protein)
        
        print(f"\nProtein sequences written to: {output_file.absolute()}")
        print(f"Total records: {len(proteins)}")
        print(f"File size: {output_file.stat().st_size} bytes")
    except Exception as e:
        print(f"Error writing CSV file: {e}")
        import traceback
        traceback.print_exc()
        raise


def main():
    parser = argparse.ArgumentParser(
        description="Extract protein sequences from SnapGene .dna files"
    )
    parser.add_argument(
        'source_dir',
        type=str,
        help='Directory containing .dna files'
    )
    parser.add_argument(
        '-o', '--output',
        type=str,
        default=None,
        help='Output CSV file path (default: auto-generated)'
    )
    
    args = parser.parse_args()
    
    source_dir = Path(args.source_dir)
    if not source_dir.exists():
        print(f"Error: Directory does not exist: {source_dir}")
        return
    
    output_file = Path(args.output) if args.output else None
    
    extract_proteins_from_directory(source_dir, output_file)


if __name__ == "__main__":
    main()
