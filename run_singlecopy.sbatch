#!/bin/bash
#SBATCH --partition=short
#SBATCH --job-name=singlcpy

SCRIPT=/scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/single_copy.py
DMND_OUTPUT=/scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/downloads/protein/all_protein/oneline_test

cd $DMND_OUTPUT
for file in ${DMND_OUTPUT}/*.matches.tsv; do
    ${SCRIPT} -m ${file} -o ${file}.cycogs.tsv
done