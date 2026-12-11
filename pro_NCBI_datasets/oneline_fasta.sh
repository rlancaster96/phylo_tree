#! /bin/bash

# this is a shell script for running oneline_fasta.py on an entire directory

# for file in /scratch/lancas-longpro_genomics3/pro_NCBI_datasets/downloads/all_genomes/*; do
#     /scratch/lancas-longpro_genomics3/pro_NCBI_datasets/oneline_fasta.py -f ${file} -o ${file}.oneline.fna;
# done

for file in /scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/downloads/all_protein/*; do
    /scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/oneline_fasta.py -f ${file} -o ${file}.oneline.faa;
done