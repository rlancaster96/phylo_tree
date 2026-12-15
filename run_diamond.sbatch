#!/bin/bash
#SBATCH --partition=short
#SBATCH --job-name=dmnd
#SBATCH --mem 10GB
#SBATCH --ntasks 1
#SBATCH --cpus-per-task 16

PROTEIN_DIR=/scratch/lancas-longpro_genomics3/phylo_tree/424_cycog_2026-12-11/syn_strains
CYCOG_DB=/scratch/lancas-longpro_genomics3/lancas-longpro_genomics2/ProSynTax/CyCOG6.dmnd

for file in ${PROTEIN_DIR}/*.faa; do
    diamond blastp -d ${CYCOG_DB} -q ${file} -o ${file}.matches.tsv --ultra-sensitive --evalue 0.001 --threads 16 --verbose
done

