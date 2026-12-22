#!/bin/bash

# This script downloads and organizes genome data (note genome or protein in the include option) from NCBI when given a list of genbank IDs.

# read through the file of genbank assembly accession numbers and download each
# save to the lab folder
GENBANK_ID_FILE=/scratch/lancas-longpro_genomics3/pro_NCBI_datasets/pro_lab_strains_genbank_ids.txt
# sort -o ${GENBANK_ID_FILE} -u ${GENBANK_ID_FILE} # remove duplicate lab strains from file.
# mkdir all_protein

while read line; do
    GENBANK=$line
    echo $GENBANK
    mkdir $GENBANK
    cd $GENBANK
    datasets download genome accession $GENBANK --include protein
    unzip *.zip
    cd ncbi_dataset/data
    STRAIN=$(/scratch/lancas-longpro_genomics3/pro_NCBI_datasets/read_json.py 2>&1)
    echo ${STRAIN}
    STRAIN_NO_WHITESPACE="${STRAIN// /_}"
    echo $STRAIN_NO_WS
    cd ${GENBANK}
    FILE=$(ls *.faa)
    echo ${FILE}
    cd ../../../..
    cp ${GENBANK}/ncbi_dataset/data/${GENBANK}/${FILE} ./all_protein/${STRAIN_NO_WHITESPACE}_${FILE}
done < $GENBANK_ID_FILE

