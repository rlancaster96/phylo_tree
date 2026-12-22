#!/bin/bash
#SBATCH --partition=short
#SBATCH --job-name=clustalo
#SBATCH --mem 5GB
#SBATCH --ntasks 1
#SBATCH --cpus-per-task 4

CYCOG_FAAS=/scratch/lancas-longpro_genomics4/phylo_tree/424_cycog_2026-12-11/clustalo_input_issues
for file in ${CYCOG_FAAS}/*.faa; do
    /usr/bin/time -v clustalo -i ${file} -o ${file}.clustalo.faa --threads=4
done