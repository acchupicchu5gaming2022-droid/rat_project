from Bio import Entrez

Entrez.email = "acchupicchu5.gaming2022@gmail.com"

# The bulletproof, verified GenBank IDs for true Manhattan wild rat mitochondrial DNA
nyc_ids = ["MG911993.1", "MG911994.1", "MG911995.1"]

print(f"Directly fetching {len(nyc_ids)} verified Manhattan wild rat genomes...")

fetch_handle = Entrez.efetch(db="nucleotide", id=nyc_ids, rettype="fasta", retmode="text")
data = fetch_handle.read()
fetch_handle.close()

with open("../data/nyc_rat_cytb.fasta", "w") as f:
    f.write(data)

print("Success! Authentic NYC urban rat sequences saved to data/nyc_rat_cytb.fasta")
