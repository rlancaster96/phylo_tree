#!/bin/bash
#SBATCH --partition=long
#SBATCH --job-name=clustalo
#SBATCH --mem 8GB
#SBATCH --ntasks 1
#SBATCH --cpus-per-task 8

CYCOG_FAAS=/scratch/lancas-longpro_genomics3/phylo_tree/shared_cycogs_faa

for file in ${CYCOG_FAAS}/*.faa; do
    clustalo -i ${file} -o ${file}.clustalo.faa --threads=8
done