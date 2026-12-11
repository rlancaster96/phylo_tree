#!/usr/bin/env python3

from os import listdir
from os.path import isfile, join
# get only files not subdirectories from the protein_files directory

protein_files="/scratch/lancas-longpro_genomics3/phylo_tree/pro_NCBI_datasets/downloads/oneline-12-9-2026"
onlyfiles = [f for f in listdir(protein_files) if isfile(join(protein_files, f))]
faa_files = [x for x in onlyfiles if x.endswith("protein.faa.oneline.faa")]
cycog_files = [x for x in onlyfiles if x.endswith(".cycogs.tsv")]

cycog424 = []

with open("/scratch/lancas-longpro_genomics3/lancas-longpro_genomics2/ProSynTax/average_cycog_length.csv", "r") as fh:
    header = fh.readline()
    for line in fh:
        line = line.strip().split(",")
        cycog = line[0]
        cycog424.append(cycog)
        
# write single copy genes file
for file in cycog_files:
    path = protein_files + "/" + file
    outpath = protein_files + "/" + file + ".singles.tsv"
    with open(path, "r") as fh, open(outpath, "w") as wh:
        header = fh.readline()
        wh.write(header)
        for line in fh:
            line_clean = line.strip().split()
            if line_clean[1] in cycog424:
                wh.write(line)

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






## This has an error in the strain name section ##

# for file in faa_files:
#     basename = file.split('.')[0]
#     strain = basename.split("_")[:1]
#     out_faa = protein_files + "/" + basename + ".single_copy.faa"
#     faa_path = protein_files + "/" + file
#     singles_path = protein_files + "/" + basename + ".faa.oneline.faa.matches.tsv.cycogs.tsv.singles.tsv"
#     genes = {}
#     with open(singles_path, "r") as singlefile:
#         header = singlefile.readline()
#         for line in singlefile:
#             line = line.strip().split()
#             gene = line[0]
#             cycog = line[1]
#             genes[gene] = cycog
#     with open(faa_path, "r") as faar, open(out_faa, "w") as faaw:
#         for line in faar:
#             if line.startswith(">"): # get fasta header
#                 line2 = line.strip().split(" ") # split the header on whitespace
#                 gene = line2[0].split(">")[1] # extract just the gene name 
#                 if gene in genes:
#                     alignmentdetails = line2[1:]
#                     # use this print string if you want to retain the original annotation from the published NCBI faa file. (NOT cycog annotation)
#                     # faaw.write(f">{strain[0]}-{genes[gene]} ({gene}) {' '.join(alignmentdetails)}\n")
#                     # use this print string if you don't want to retain any annotation info from the original faa file.
#                     faaw.write(f">{strain[0]}-{genes[gene]} ({gene})\n")
#                     seq = faar.readline()
#                     faaw.write(seq)
#                 else:
#                     continue

                