#!/usr/bin/env python3

# this script renames the headers so they're all the same for each individual strain.

from os import listdir
from os.path import isfile, join
# get only files not subdirectories from the protein_files directory
clustalo_files = "/scratch/lancas-longpro_genomics4/phylo_tree/424_cycog_2026-12-11/clustalo_input_issues"

onlyfiles = [f for f in listdir(clustalo_files) if isfile(join(clustalo_files, f))]
faa_files = [x for x in onlyfiles if x.endswith(".clustalo.faa")]


for file in faa_files:
    outfile = clustalo_files + "/" + file + ".renamed.fasta"
    with open(file, "r") as fh, open(outfile, "w") as wh:
        for line in fh:
            if line.startswith(">"):
                line = line.strip().split("-")
                strainname = line[0] + "\n"
                wh.write(strainname)
            else:
                wh.write(line)