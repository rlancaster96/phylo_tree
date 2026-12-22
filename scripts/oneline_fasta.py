#!/usr/bin/env python3

# this script converts multi-line FASTAs to one-line FASTAs (removes newline)

import argparse
def get_args():
    parser = argparse.ArgumentParser(description="")
    parser.add_argument("-f", "--infile", help="Specify the input file name", required=True, type=str)
    parser.add_argument("-o", "--outfile", help="Specify the output file name", required=True, type=str)
    return parser.parse_args()
args = get_args()

def oneline_fasta(readfile, writefile):
    '''Converts a fasta file with multiple sequence lines per record to one sequence line per record.'''
    with open(readfile, "r") as readfh, open(writefile, "w") as writefh:
        seq = ""
        while True:
            line = readfh.readline().strip()
            if not line:
                break
            if line.startswith(">"):
                if seq != "":
                    writefh.write(f"{seq}\n")
                seq = ""
                writefh.write(f"{line}\n")
            else:
                seq += line
        writefh.write(seq)
        return

oneline_fasta(args.infile, args.outfile)