#!/usr/bin/env python3

# this script takes a matched file output from diamond blastp, finds genes that align only to a single cycog, and returns a file of single copy genes and their aligned cycog. 
# Effectively this removes orthologous genes (genes with multiple copies in the genome).

# put all genes and their aligned cycogs into a dictionary; first hit from the matched output from diamond with blastp

import argparse
def get_args():
    parser = argparse.ArgumentParser(description="Takes the output of a diamond blast (matches.tsv) and outputs genes that align to a single CyCOG; textfile returns the cycog and gene.")
    parser.add_argument("-m", "--matchfile", help="Specify the file name for read 1", required=True, type=str)
    parser.add_argument("-o", "--outfile", help="Specify the file name for index 1", required=True, type=str)
    return parser.parse_args()

args = get_args()

gene_ids = {}
with open(args.matchfile, "r") as f:
    for line in f:
        line = line.strip().split()
        gene_id = line[0]
        strain_and_cycog = line[1]
        cycog = strain_and_cycog.split('|')[1]
        if gene_id not in gene_ids:
            gene_ids[gene_id] = cycog
        else: # ignore anything but the first hit.
            continue


## find genes that matched to a unique cycog

# make a list of all cycogs
cycog_list = []
single_copies_dict = {}
for gene,cycog in gene_ids.items():
    cycog_list += [cycog]

# count instances of cycogs 
cycogs_instances_dict={}
for gene,cycog in gene_ids.items():
    cycogs_instances_dict[cycog] = cycog_list.count(cycog)

# get cycog instaces with only a count of 1
single_cogs = {key: val for key, val in cycogs_instances_dict.items() if val in [1]}
single_cog_list = list(single_cogs.keys())

single_genes = {key: val for key, val in gene_ids.items() if val in single_cog_list}

with open(args.outfile, "w") as f:
    f.write("Gene\tCyCOG\n")
    for gene,cycog in single_genes.items():
        f.write(f"{gene}\t{cycog}\n")
