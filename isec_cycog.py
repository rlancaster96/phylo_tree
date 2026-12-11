#!/usr/bin/env python3

protein_files="/scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/downloads/oneline-12-9-2026"
outfile= protein_files + "/single_copy_cycogs.tsv"

from os import listdir
from os.path import isfile, join
# get only files not subdirectories from the protein_files directory
onlyfiles = [f for f in listdir(protein_files) if isfile(join(protein_files, f))]

# get files from the output of single_copy.py
cycog_files = [x for x in onlyfiles if x.endswith(".cycogs.tsv")]
faa_files = [x for x in onlyfiles if x.endswith("protein.faa.oneline.faa")]

# initiate dict
from collections import defaultdict
cycog_sets_dict = defaultdict(set)

# loop through the files in the protein_files directory to get all cycogs
for file in cycog_files:
    path = protein_files + "/" + file
    with open(path, "r") as fh:
        header = fh.readline()
        cycog_set = set()
        for line in fh:
            line = line.strip().split()
            gene = line[0]
            cycog = line[1]
            cycog_set.add(cycog)
        cycog_sets_dict[file] = cycog_set

all_cycog_sets = []
# I cant figure out why I cant just do for x,y in dict so I have set it up to call values by key name in a for loop.
for file in cycog_files:
    all_cycog_sets.append(cycog_sets_dict[file])
# get the intersect of all cycogs sets from each protein file.
intersect = set.intersection(*all_cycog_sets)

with open(outfile, "w") as wh:
    for cycog in intersect:
        wh.write(f"{cycog}\n")


# write single copy genes file
for file in cycog_files:
    path = protein_files + "/" + file
    outpath = protein_files + "/" + file + ".singles.tsv"
    with open(path, "r") as fh, open(outpath, "w") as wh:
        header = fh.readline()
        wh.write(header)
        for line in fh:
            line_clean = line.strip().split()
            if line_clean[1] in intersect:
                wh.write(line)

# # filter the .faa file to only include the single copy genes.
# for file in faa_files:
#     basename = file.split('.')[0]
#     out_faa = protein_files + "/" + basename + ".single_copy.faa"
#     faa_path = protein_files + "/" + file
#     singles_path = protein_files + "/" + basename + ".faa.matches.tsv.cycogs.tsv.singles.tsv"
#     genes = []
#     with open(singles_path, "r") as singlefile:
#         header = singlefile.readline()
#         for line in singlefile:
#             line = line.strip().split()
#             gene = line[0]
#             genes.append(gene)
#     with open(faa_path, "r") as faar, open(out_faa, "w") as faaw:
#         for line in faar:
#             if line.startswith(">"): # get fasta header
#                 line2 = line.split(" ") # split the header on whitespace
#                 gene = line2[0].split(">")[1] # extract just the gene name 
#                 if gene in genes:
#                     faaw.write(line)
#                     seq = faar.readline()
#                     faaw.write(seq)
#                 else:
#                     continue

for file in faa_files:
    # get strain name from file name
    basename = file.split('.')[0]
    strain_all = basename.split(".")[0]
    strainlist = basename.split("_")[:-1]
    strainname = ('_'.join(strainlist))
    out_faa = protein_files + "/" + basename + ".single_copy.faa"
    faa_path = protein_files + "/" + file
    singles_path = protein_files + "/" + basename + ".faa.oneline.faa.matches.tsv.cycogs.tsv.singles.tsv"
    genes = {}
    with open(singles_path, "r") as singlefile:
        header = singlefile.readline()
        for line in singlefile:
            line = line.strip().split()
            gene = line[0]
            cycog = line[1]
            genes[gene] = cycog
    with open(faa_path, "r") as faar, open(out_faa, "w") as faaw:
        for line in faar:
            if line.startswith(">"): # get fasta header
                line2 = line.strip().split(" ") # split the header on whitespace
                gene = line2[0].split(">")[1] # extract just the gene name 
                if gene in genes:
                    alignmentdetails = line2[1:]
                    # use this print string if you want to retain the original annotation from the published NCBI faa file. (NOT cycog annotation)
                    # faaw.write(f">{strainname}-{genes[gene]} ({gene}) {' '.join(alignmentdetails)}\n")
                    # use this print string if you don't want to retain any annotation info from the original faa file.
                    faaw.write(f">{strainname}-{genes[gene]} ({gene})\n")
                    seq = faar.readline()
                    faaw.write(seq)
                else:
                    continue

                
