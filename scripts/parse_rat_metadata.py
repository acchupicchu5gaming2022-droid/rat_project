from Bio import Entrez
from Bio import SeqIO

Entrez.email = "acchupicchu5.gaming2022@gmail.com"

print("Reading raw data...")
sequences = list(SeqIO.parse("../data/nyc_rat_cytb.fasta", "fasta"))
ids = [seq.id for seq in sequences]

print("Scanning all metadata boxes on NCBI...")
handle = Entrez.efetch(db="nucleotide", id=ids, rettype="gb", retmode="text")
records = list(SeqIO.parse(handle, "genbank"))
handle.close()

for record in records:
    location_clues = []
    
    # Check the main definition text line
    location_clues.append(record.description)
    
    # Check all the hidden passport tags
    for feature in record.features:
        if feature.type == "source":
            for tag in ["country", "isolate", "strain", "note"]:
                if tag in feature.qualifiers:
                    location_clues.append(feature.qualifiers[tag][0])
    
    # Combine all clues into one text string to look for your target regions
    full_text = " ".join(location_clues).lower()
    
    origin = "Other"
    if any(word in full_text for word in ["new york", "nyc", "manhattan"]):
        origin = "NEW YORK CITY"
    elif any(word in full_text for word in ["vietnam", "thailand", "cambodia", "laos", "haha", "asia"]):
        origin = "SOUTHEAST ASIA"
        
    print(f"ID: {record.id} -> Detected Origin: {origin} (Clues: {location_clues[:2]})")
