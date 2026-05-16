from Bio import SeqIO
from Bio.Align import PairwiseAligner

print("Loading cleaned gene-only dataset...")
try:
    sequences = list(SeqIO.parse("../data/combined_rats_clean.fasta", "fasta"))
    nyc_cytb = sequences[6]      # Sliced NYC sequence (1144 bp)
    se_asia_cytb = sequences[6]  # First SE Asia Haha fragment (629 bp)
except Exception as e:
    print("Error opening file. Double check that data/combined_rats_clean.fasta exists!")
    exit()

print(f"\nRunning Local Alignment: Finding {se_asia_cytb.id} inside {nyc_cytb.id}...")

# Local mode is mandatory when comparing a fragment to a longer gene sequence
aligner = PairwiseAligner()
aligner.mode = 'local'

# Set standard match/gap parameters to optimize local tracking
aligner.match_score = 1
aligner.mismatch_score = 0
aligner.open_gap_score = -1
aligner.extend_gap_score = -1

alignments = aligner.align(nyc_cytb.seq, se_asia_cytb.seq)
best_alignment = alignments[0]

# Calculate identity strictly based on the region where they actually overlap
score = best_alignment.score
fragment_len = len(se_asia_cytb.seq)
identity_percentage = (score / fragment_len) * 100

print("\n" + "="*45)
print("   DEFINITIVE GENOMIC REPORT FOR YOUR PAPER   ")
print("="*45)
print(f"NYC Gene Slice Length: {len(nyc_cytb.seq)} bp")
print(f"SE Asia Gene Length: {fragment_len} bp")
print(f"Overlapping Match Score: {score}")
print(f"Sequence Identity (Genetic Similarity): {identity_percentage:.2f}%")
print("="*45)

with open("../results/final_alignment_report.txt", "w") as f:
    f.write(f"Definitive Local Gene Comparison\n")
    f.write(f"Comparison: {nyc_cytb.id} vs {se_asia_cytb.id}\n")
    f.write(f"Sequence Identity: {identity_percentage:.2f}%\n")
print("\nFinal results locked and saved to results/final_alignment_report.txt!")
