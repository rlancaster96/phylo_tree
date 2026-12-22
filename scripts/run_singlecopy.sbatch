#!/bin/bash
#SBATCH --partition=short
#SBATCH --job-name=singlcpy

SCRIPT=/scratch/lancas-longpro_genomics3/phylo_tree/single_copy.py
DMND_OUTPUT=/scratch/lancas-longpro_genomics3/phylo_tree/424_cycog_2026-12-11/oneline_12-11-2026
cd $DMND_OUTPUT
for file in ${DMND_OUTPUT}/*.matches.tsv; do
    ${SCRIPT} -m ${file} -o ${file}.cycogs.tsv
done