from Bio import Entrez
from Bio import SeqIO

# Tell NCBI who you are
Entrez.email = "acchupicchu5.gaming2022@gmail.com"

# Define your search query (Example: NYC Rattus rattus Cytb)
query = 'Rattus norvegicus[Organism] AND (cytb OR "cytochrome b" OR cob)'

print("Searching NCBI...")
handle = Entrez.esearch(db="nucleotide", term=query, retmax=50)
record = Entrez.read(handle)
handle.close()

id_list = record["IdList"]
print(f"Found {len(id_list)} sequences. Downloading...")

# Fetch the actual FASTA sequences
if id_list:
    fetch_handle = Entrez.efetch(db="nucleotide", id=id_list, rettype="fasta", retmode="text")
    data = fetch_handle.read()
    fetch_handle.close()
    
    # Save to your data folder
    with open("../data/se_asia_rat_cytb.fasta", "w") as f:
        f.write(data)
    print("Download complete! Saved to data/nyc_rat_cytb.fasta")
else:
    print("No sequences found with that exact query.")
