#!/usr/bin/env python3

# this script gets the strain info from the json file that accompanies an NCBI genome download
# used in ncbi_genomes shell script to name files.

import json
with open("assembly_data_report.jsonl", "r", encoding="utf-8") as file:
    data = json.load(file)
# print(data)
print(data["organism"]["infraspecificNames"]["strain"])

