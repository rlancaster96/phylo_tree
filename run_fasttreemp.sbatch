#!/bin/bash
#SBATCH --partition=short
#SBATCH --job-name=fasttree
#SBATCH --mem 10GB
#SBATCH --ntasks 1
#SBATCH --cpus-per-task 8

export OMP_NUM_THREADS=8
~/FastTree -lg -boot 100 concatenate_1_2026-10-12.fas > lab_strains_2026-12-10.tree