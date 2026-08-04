"""
StCDF1 (Solanum tuberosum cyclic DOF factor 1) — Sequence Analysis
Accession: NM_001318682.1 | Curated RefSeq mRNA | 1185 nt | 394 aa protein
Days 1-4: Sequence retrieval, GC content, and translation
"""

from Bio.Seq import Seq

# -----------------------------------------------------------
# DAY 1: Sequence retrieved from NCBI (NM_001318682.1)
# Paste the FASTA sequence below (NO header line, just the ATGC letters)
# Triple quotes allow multi-line pasting without errors
# -----------------------------------------------------------
raw_sequence = """ATGTCTGAAGTTAGAGATCCTGCTATTAAGCTGTTTGGTAAAACAATTGGTATGACACAACAAGAAACCA
ATTGTGTTTATCTTCATGATGATCATACAACCTCATCCCCTCTTTCAATTGATGATGATAAGATCACTTT
AGAAGGAGAATTTACACAAAGCAAACAAGATGATGAACTTGTCGATCCAACTGCAGACTCGTCGATTGAA
CCAGAAACATCATCTGGTATAAGCGATGACATCAAGATGCAGGATGCAGATAAAGAAACATTATCATCAA
AATCTATCGAGGAGGAGGATTCGAGTGAGGAAAAGGCACTCAAGAAGCCTGATAAATTGATTCCATGTCC
GCGATGTAATAGCATGGAAACAAAGTTCTGTTATTACAACAATTACAACGTCAACCAGCCTCGTTACTTC
TGCAAGAACTGCCAGAGATATTGGACTGCTGGAGGGACAATGAGAAATGTGCCTGTGGGATCTGGTCGCC
GAAAGAACAAGAGTTCTTCCATTTCAAATTATCCTCTTCAAGCAGGTCGGGTCGAAGCAGCAGCTCACGG
AATGCATCTTCCTGCTTTAAGGACAAATGGAACTGTCCTTACATTTGGATCAGATAAACCCCTTTGTGAT
TCAATGGTTTCTGCATTGAACTTAGCTGAGAATTCACATAATATGAATCGAAATGAATTCCATGGATCCG
AACGAAGAATGCCTGCAATCGGGAATGATCAATCAAATGGAACTTGTAGTACAGCCTCAAGTGTAACTGA
CAAAGAAAGCAGTGCTGGTACTCATGATTTAGCAAATTGGAATAATTTCCAGCCATTTCCTCCTCAAGTA
CCGTACTTTCAGGGCGCTCCGTGGCCTTATTCTGGCTTTCCAGTATCATTCTATCCAGCAACACCGTACT
GGGGCTGCACCGTAGCAAACCCTTGGAACGTACCTTGGCTTTCTTCTGATCAATCATCAGTCCAGAACAA
CAGTCCTACTTCACCAACATTAGGAAAACATTCTCGGGATGAAAGCAAGATTGATCCATCACAATCACGG
AGAAGAGATGCTAATTTGCAGAATAGAGAAGGCGAGAGATGTGTACTGATTCCAAAGACATTAAGGATTC
ATGATCCAAATGAAGCGGCTAAAAGCTCTATATGGTCAACACTAGTCACTAGGTATCAGGAATGA"""

# -----------------------------------------------------------
# DAY 3: Clean the sequence
# Multi-line pasted sequences contain hidden newline characters (\n)
# that inflate len() and break translation if not removed.
# This step is REQUIRED every time you start a fresh Python session.
# -----------------------------------------------------------
sequence = "".join(raw_sequence.splitlines())   # removes line breaks
sequence = sequence.replace(" ", "")            # removes stray spaces

print("=== Sequence Check ===")
print("Length:", len(sequence))                 # should be 1185 for StCDF1
print()

# -----------------------------------------------------------
# DAY 2 & 3: GC Content
# GC% = (count of G + count of C) / total length * 100
# -----------------------------------------------------------
g_count = sequence.count("G")
c_count = sequence.count("C")
gc_content = (g_count + c_count) / len(sequence) * 100

print("=== GC Content ===")
print(f"G count: {g_count}")
print(f"C count: {c_count}")
print(f"GC content: {gc_content:.2f}%")          # expected ~41% for StCDF1
print()

# -----------------------------------------------------------
# DAY 4: Translation (DNA -> Protein)
# Biopython's Seq object reads the sequence in codons (groups of 3)
# and converts each codon to its amino acid using the genetic code.
# The stop codon is shown as '*' in the output, not silently removed.
# -----------------------------------------------------------
seq_obj = Seq(sequence)
protein = seq_obj.translate()

print("=== Translation ===")
print("Protein sequence:")
print(protein)
print()
print("Protein length (excluding stop):", len(protein) - 1)  # expected 394
