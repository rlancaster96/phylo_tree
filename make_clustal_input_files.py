#!/usr/bin/env python3

# sort reads into dictionary of 

# {cycog1 : [(header1, sequence1), (header2, sequence2), (header3, sequence3)], cycog2 : [(header1, sequence1), (header2, sequence2), (header3, sequence3)]}

# then iterate through the dictionary and write a fasta file for each cycog.

from os import listdir
from os.path import isfile, join
# get only files not subdirectories from the protein_files directory
protein_files = "/scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/downloads/protein/all_protein/oneline_test"

onlyfiles = [f for f in listdir(protein_files) if isfile(join(protein_files, f))]
faa_files = [x for x in onlyfiles if x.endswith("single_copy.faa")]

cycogs_dict = {}

for file in faa_files:
    path = protein_files + "/" + file
    with open(path, "r") as fh:
        for line in fh:
            header = line
            line_clean = line.strip().split()
            strain_cycog = line_clean[0].split("-")
            cycog = strain_cycog[-1]
            sequence = fh.readline()
            with open(f"{cycog}.faa", "a") as wh:
                wh.write(header)
                wh.write(sequence)
            
            # cycogs_dict[cycog] = (line, sequence)

# print(cycogs_dict)

# for cycog, lists in cycogs_dict:
#     print(cycog)
    # with open({cycog}.faa, "a") as wh:
    #     wh.write(header)
    #     wh.write(sequence)
