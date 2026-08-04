StCDF1 Bioinformatics Analysis
Sequence-level characterization of the Solanum tuberosum CDF1 (cyclic DOF factor 1) gene, as part of an independent plant bioinformatics learning program.
Research Question
What are the basic sequence-level properties (composition, coding potential) of the StCDF1 transcript, and how can these be verified computationally from public reference data rather than assumed?
Background
CDF1 (Cycling DOF Factor 1) is a transcription factor involved in the regulation of flowering time and tuberization in potato (Solanum tuberosum), acting as a repressor upstream of the StSP6A florigen pathway. Establishing a clean, verified reference sequence is the necessary first step before any downstream comparative or functional analysis (BLAST, alignment, domain analysis).
Dataset
Item
Detail
Gene
StCDF1 (LOC102603307)
Accession
NM_001318682.1
Type
NCBI curated RefSeq mRNA
Length
1185 nt
Protein length
394 aa
Source
NCBI Nucleotide
Access date
August 2026
The NM_ (curated) accession was deliberately chosen over two available XM_ (computationally predicted) transcript variants, based on higher confidence in curated RefSeq annotation.
Methods
Sequence retrieval — FASTA sequence obtained directly from the NCBI RefSeq record.
Completeness verification — confirmed presence of a start codon (ATG) and in-frame stop codon (TGA) at the sequence boundaries.
GC content — calculated as (G count + C count) / total length × 100, using Python string methods.
Translation — DNA sequence translated to protein using Biopython's Seq.translate() (standard genetic code), and cross-checked against the NCBI-annotated protein length.
Tools
Python 3.14
Biopython 1.87
How to Run
Install Biopython: python -m pip install biopython
Open StCDF1_analysis_day1to4.py
Replace the placeholder with the full FASTA sequence from NM_001318682.1 (header line excluded)
Run the script: python StCDF1_analysis_day1to4.py
Results
Metric
Value
Sequence length
1185 nt
GC content
≈ 41%
Translated protein length
394 aa (matches NCBI annotation)
Stop codon
TGA (confirmed)
Interpretation: The transcript is moderately AT-rich (~59% AT), consistent with typical plant nuclear gene composition. The independently translated protein length exactly matches the NCBI-annotated 394 aa, confirming the retrieved sequence is complete and correctly framed.
Limitations
GC content and translation were assessed only at the sequence level; no expression, structural, or functional data are included at this stage.
Only one of three annotated transcript variants (NM_001318682.1) was analyzed; alternative splice variants (X1, X2) were not characterized.
Next Steps
BLAST-based homolog identification across related Solanum and other plant species
Multiple sequence alignment and phylogenetic placement
Protein domain/motif analysis (DOF zinc finger domain)
Reproducibility
Script: StCDF1_analysis_day1to4.py
Raw sequence source: NCBI RefSeq NM_001318682.1 (unmodified, publicly available)
Software versions documented above
References
NCBI Nucleotide Database: https://www.ncbi.nlm.nih.gov/nuccore/NM_001318682.1# stcdf1-bioinformatics-analysis
