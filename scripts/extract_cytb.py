from Bio import SeqIO

print("Opening the manual NYC mitochondrial genomes file...")
# Load all records present in your manual file
nyc_genomes = list(SeqIO.parse("../data/nyc_rat_cytb.fasta", "fasta"))
print(f"Detected {len(nyc_genomes)} full-length NYC records.")

extracted_records = []

# Coordinates for the mitochondrial Cytochrome b gene in Rattus norvegicus
cytb_start = 14139
cytb_end = 15283

for record in nyc_genomes:
    print(f"Processing {record.id} (Length: {len(record.seq)} bp)...")
    
    # Slice the gene window
    cytb_seq = record.seq[cytb_start:cytb_end]
    
    # Create a new record copy with updated metadata
    clean_record = record
    clean_record.seq = cytb_seq
    clean_record.id = f"{record.id}_cytb"
    clean_record.description = f"{record.description} [Extracted Cytochrome b Gene]"
    
    extracted_records.append(clean_record)

# Save all 4 extracted genes into a clean file
SeqIO.write(extracted_records, "../data/nyc_rat_cytb_extracted.fasta", "fasta")
print(f"\nSuccess! Extracted Cytochrome b genes from all {len(extracted_records)} isolates.")
print("Saved to data/nyc_rat_cytb_extracted.fasta")
