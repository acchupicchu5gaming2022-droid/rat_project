from Bio import SeqIO

print("Opening messy Southeast Asia file...")
messy_records = list(SeqIO.parse("../data/se_asia_rat_cytb.fasta", "fasta"))
print(f"Total sequences in original file: {len(messy_records)}")

# Keep ONLY records that have 'Haha' in their ID or description
clean_records = [r for r in messy_records if "Haha" in r.id or "Haha" in r.description]

print(f"Filtered out the noise. Authentic 'Haha' sequences found: {len(clean_records)}")

# Overwrite the file with ONLY the clean sequences
SeqIO.write(clean_records, "../data/se_asia_rat_cytb.fasta", "fasta")
print("Success! data/se_asia_rat_cytb.fasta is now 100% clean.")
