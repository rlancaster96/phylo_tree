#!/bin/bash
#SBATCH --partition=short
#SBATCH --job-name=dmnd
#SBATCH --mem 10GB
#SBATCH --ntasks 1
#SBATCH --cpus-per-task 4

PROTEIN_DIR=/scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/downloads/protein/all_protein/oneline_test
CYCOG_DB=/scratch/lancas-longpro_genomics3/lancas-longpro_genomics2/ProSynTax/CyCOG6.dmnd

for file in ${PROTEIN_DIR}/*; do
    diamond blastp -d ${CYCOG_DB} -q ${file} -o ${file}.matches.tsv --mid-sensitive --threads 4 --verbose
done

