"""
Test script to examine a sample SnapGene .dna file and extract proteins
"""

from snapgene_reader import snapgene_file_to_seqrecord
from Bio.Seq import Seq
from pathlib import Path
import sys


def test_sample_file(dna_file_path):
    """Test parsing a sample SnapGene file"""
    
    dna_file = Path(dna_file_path)
    
    if not dna_file.exists():
        print(f"File not found: {dna_file}")
        return
    
    print(f"Testing file: {dna_file.name}")
    print("=" * 60)
    
    try:
        # Parse the SnapGene file
        seq_record = snapgene_file_to_seqrecord(str(dna_file))
        
        print(f"Sequence ID: {seq_record.id}")
        print(f"Sequence length: {len(seq_record.seq)} bp")
        print(f"Number of features: {len(seq_record.features)}")
        
        print("\nFeatures found:")
        print("-" * 60)
        for i, feature in enumerate(seq_record.features):
            print(f"\nFeature {i+1}:")
            print(f"  Type: {feature.type}")
            print(f"  Location: {feature.location}")
            if hasattr(feature, 'qualifiers'):
                print(f"  Qualifiers: {list(feature.qualifiers.keys())}")
                for key, value in feature.qualifiers.items():
                    if key not in ['translation']:  # Skip long translations in preview
                        print(f"    {key}: {value}")
        
        # Extract CDS features and translate
        print("\n" + "=" * 60)
        print("Extracting protein sequences from CDS features:")
        print("-" * 60)
        
        protein_count = 0
        for feature in seq_record.features:
            if feature.type == "CDS":
                protein_count += 1
                cds_seq = feature.extract(seq_record.seq)
                protein_seq = cds_seq.translate(to_stop=True)
                
                # Get protein identifier (prioritize label, then gene, then product)
                # Qualifiers can be lists or strings, so handle both
                def get_qualifier_value(qualifiers, key):
                    """Safely get qualifier value, handling both list and string types"""
                    if key not in qualifiers:
                        return None
                    value = qualifiers[key]
                    if isinstance(value, list):
                        return value[0] if value else None
                    return value
                
                protein_id = "unknown"
                protein_id = (get_qualifier_value(feature.qualifiers, "label") or
                             get_qualifier_value(feature.qualifiers, "gene") or
                             get_qualifier_value(feature.qualifiers, "product") or
                             get_qualifier_value(feature.qualifiers, "protein_id") or
                             "unknown")
                
                # Debug: show what we found
                print(f"  Qualifier values - label: {feature.qualifiers.get('label')}, "
                      f"gene: {feature.qualifiers.get('gene')}, "
                      f"product: {feature.qualifiers.get('product')}")
                
                print(f"\nProtein {protein_count}: {protein_id}")
                print(f"  CDS length: {len(cds_seq)} bp")
                print(f"  Protein length: {len(protein_seq)} aa")
                print(f"  Protein sequence (first 50 aa): {str(protein_seq)[:50]}...")
        
        if protein_count == 0:
            print("No CDS features found in this file.")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sample_file = sys.argv[1]
    else:
        # Default sample file
        sample_file = r"C:\Users\alexk\ACIES BIO d.o.o\Department of Genetics - Documents\SnapGene Collections\BSUBTILIS\DNA Files\TZAB\Constructs\Plasmids\pBSO\pBS0-P15-RBSs1 mutated_AMPk_XaCa.dna"
    
    test_sample_file(sample_file)
