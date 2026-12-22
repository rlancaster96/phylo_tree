Date: 12-22-2026

Author: Ruben Lancaster

This repo contains code for generating phylogenetic trees of Bluewater Lab strains of Prochloroccocus. 

Methods are based on [Coe et al 2025](https://www.nature.com/articles/s41597-025-06164-5)

## Methods: 
1. Download files from NCBI. Scripts: [`ncbi_genomes.sbatch`](./scripts/ncbi_genomes.sbatch), [`read_json.py`](./scripts/read_json.py). Create a list of assembly IDs to download [`pro_lab_strains_genbank_ids.txt`](phylo_tree/pro_NCBI_datasets/pro_lab_strains_genbank_ids.txt) and pass this list to `ncbi_genomes.sbatch`, which uses [ncbi_datasets](https://anaconda.org/channels/conda-forge/packages/ncbi-datasets-cli/overview) to download. I downloaded all lab strains plus 4 representative Synechococcus. Some downloads had to be done manually because of issues with the ncbi_datasets command line client. Assemblies downloaded were the most current available as of November 2026.

| Strain | Assembly |
| ------ | -------- |
|	AS9601	|	GCA_000015645.1	|
|	Dvax-bc1017	|	GCA_047302725.1	|
|	G4PB16	|	GCA_059772465.1	|
|	G4PB17	|	GCA_059772445.1	|
|	GP2	|	GCA_047302875.1	|
|	MED1	|	GCA_047305115.1	|
|	MED4	|	GCA_000011465.1	|
|	MIT0601	|	GCA_047304625.1	|
|	MIT0602	|	GCA_047304615.1	|
|	MIT0604	|	GCA_000757845.1	|
|	MIT0702	|	GCA_047302865.1	|
|	MIT0703	|	GCA_047303465.1	|
|	MIT0714	|	GCA_047302755.1	|
|	MIT0915	|	GCA_027359475.1	|
|	MIT0917	|	GCA_027359575.1	|
|	MIT0918	|	GCA_027359415.1	|
|	MIT0919	|	GCA_027359375.1	|
|	MIT1012	|	GCA_047302745.1	|
|	MIT1201	|	GCA_047303415.1	|
|	MIT1214	|	GCA_027359355.1	|
|	MIT1223	|	GCA_034092465.1	|
|	MIT1227	|	GCA_047303345.1	|
|	MIT1304	|	GCA_047305015.1	|
|	MIT1307	|	GCA_034092395.1	|
|	MIT1314	|	GCA_034093315.1	|
|	MIT1327	|	GCA_047304785.1	|
|	MIT1341	|	GCA_034092415.1	|
|	MIT2302	|	GCA_059772385.1	|
|	MIT2304	|	GCA_059772405.1	|
|	MIT2306	|	GCA_059772365.1	|
|	MIT2308	|	GCA_059772345.1	|
|	MIT2309	|	GCA_059772305.1	|
|	MIT9107	|	GCA_047302795.1	|
|	MIT9116	|	GCA_047303505.1	|
|	MIT9123	|	GCA_047305135.1	|
|	MIT9201	|	GCA_047305125.1	|
|	MIT9202	|	GCA_000158595.1	|
|	MIT9301	|	GCA_000015965.1	|
|	MIT9302	|	GCA_047947085.1	|
|	MIT9303	|	GCA_000015705.1 	|
|	MIT9312	|	GCA_000012645.1	|
|	MIT9313	|	GCA_000011485.1	|
|	MIT9321	|	GCA_047305145.1	|
|	MIT9322	|	GCA_047304535.1	|
|	NATL2A	|	GCA_000012465.1	|
|	SB	|	GCA_047305225.1	|
|	SS120	|	AE017126.1	|
|	SS2	|	GCA_047302765.1	|
|	SS35	|	GCA_047304605.1	|
|	SS51	|	GCA_047302855.1	|
|	SS52	|	GCA_047302975.1	|
|	CC9605	|	GCA_000012625.1	|
|	CC9311	|	GCA_000014585.1	|
|	WH8102	|	GCA_000195975.1	|
|	WH8020	|	GCA_001040845.1	|


2. Convert multi-line fastas to one line using [`oneline_fasta.sh`](./scripts/oneline_fasta.sh) for ease of use with python scripts at later steps.
3. Blastp against CyCOGv6.0 database using `diamond` version 2.2.9 on ultra-sensitive mode [`run_diamond.sbatch`](./scripts/run_diamond.sbatch). I used the CyCOGv6.0 database hosted on Zenodo here: [CyCOG6.dmnd](https://zenodo.org/records/15446351). CyCOGv6.0 was published in [Berube et al 2018](https://www.nature.com/articles/sdata2018154), and the diamond database is available from [Coe et al 2025](https://www.nature.com/articles/s41597-025-06164-5). The command run was: `diamond blastp -d ${CYCOG_DB} -q ${file} -o ${file}.matches.tsv --ultra-sensitive --evalue 0.001 --threads 16 --verbose`
4. Run blastp output (.faa files and .matches files) through [`run_singlecopy.sbatch`](./scripts/run_singlecopy.sbatch) to retrieve the first hit and only return genes that have a 1:1 relationship with each cycog (ie single copy, no genes with duplications).
5. Run output from `single_copy` through `isec_cycog_fromlist.py` to find cycogs that are within the list of 424 from Coe paper. This list of 424 cycogs is available here [`average_cycog_length.csv`](https://zenodo.org/records/15446351). 
6. Run [`make_clustal_input_files.py`](./scripts/make_clustal_input_files.py) to reformat into files per cycog.
7. Run quality checks. There were some issues with my code where incorrect newlines where fasta headers are appended to the end of a sequence. Find problem files with: 
    ```
    grep -E "[a-zA-Z0-9]>" ./clustalo_input/*
    ```
8. Run clustalo v1.2.4 with [`run_clustalo.sbatch`](./scripts/run_clustalo.sbatch)
9. Format files for MEGA input with [`make_mega_input_files.py`](./scripts/make_mega_input_files.py)
10. Concatenate sequences with MEGA v11.0.13 (run locally on RL laptop)
11. Run the concatenated sequence in fasttreeMP v2.2.0 with same specs as Coe paper `~/FastTree -lg -boot 100 concatenated_sequence.fas > tree` with [`run_fasttreemp.sbatch`](./scripts/run_fasttreemp.sbatch)
12. Visualize newick tree file using R [`view_lab_tree.R`](./scripts/view_lab_tree.R). SS51 and MIT1304 did not resolve correct taxonomy and were dropped from the tree.

![Circular Lab strains tree](./svgs/circular_lab_strains_tree.svg)

![Rectangular Lab strains tree](./svgs/rectangular_lab_strains_tree.svg)


References

Coe, Allison, James I. Mullet, Nhi N. Vo, et al. 2025. “A Curated Protein Dataset for Taxonomic Classification of Prochlorococcus and Synechococcus in Metagenomes.” Scientific Data 12 (1): 1895. https://doi.org/10.1038/s41597-025-06164-5.

Berube, Paul M., Steven J. Biller, Thomas Hackl, et al. 2018. “Single Cell Genomes of Prochlorococcus, Synechococcus, and Sympatric Microbes from Diverse Marine Environments.” Scientific Data 5 (1): 180154. https://doi.org/10.1038/sdata.2018.154.