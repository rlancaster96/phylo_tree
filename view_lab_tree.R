## This R script plots a phylogenetic tree from a newick file output from FastTree ##
## Author: Ruben Lancaster ##
## Helpful references: https://yulab-smu.top/treedata-book/chapter5.html , https://bionesiacourse.github.io/2021Course/r-ggtree_edit.html ##

# load libraries 
library(tidyverse)
library(tidytree)
library(treeio)
library(ggtree)
library(ggtreeExtra)
library(svglite)

# set working directory
setwd("//wsl.localhost/Ubuntu/home/ruben/PSU/proj_compare_gen")

# read in clade information and tree data 
tree = read.tree("lab_strains_2026-12-14.tree")

# make a treedata object to clean up labels
treetbl = as_tibble(tree)
treetbl$label = sub("_", "", treetbl$label) # remove underscores from names
treetbl$label = sub("Dvax", "Dvax-bc1017", treetbl$label) # add entire name for Dvax

# convert to phylo object
treedata = as.phylo(treetbl)

# node 94 is the node separating the synechococcus outgroup, reroot at this outgroup node, resolve root to display root with rectangular tree
rert_tree = root(treedata, node = 94, edgelabel = TRUE, resolve.root = TRUE) %>% 
  drop.tip( c("SS51", "MIT1304")) # remove SS51 and MIT1304 from analysis: did not resolve correctly 

# display a temporary tree to get nodes for labelling in next step
ggtree(rert_tree) + geom_text(aes(label=node), size = 2, hjust=-.3)

# Plot a circular phylogram with labeled clades 
ggtree(rert_tree, aes(x, y), layout = "circular") + 
   
  geom_hilight(node=76, fill="forestgreen", alpha=0.6, extend = 0.36) + # HLI
  geom_cladelab(node=76, label="HLI", textcolor="black", offset = 0.25, barcolor=NA, fontsize = 10) +
  
  geom_hilight(node=62, fill="goldenrod", alpha=0.6, extend = 0.3) + # HLII
  geom_cladelab(node=62, label="HLII", textcolor="black", offset = 0.15, barcolor=NA, fontsize = 10) +
  
  geom_hilight(node=78, fill="steelblue", alpha=0.6, extend = 0.578) + # LLI
  geom_cladelab(node=78, label="LLI", textcolor="black", offset = 0.4, barcolor=NA, fontsize = 10) +
  
  geom_hilight(node=89, fill="plum4", alpha=0.6, extend = 0.641) + # LLII/III
  geom_cladelab(node=89, label="LLII/III", textcolor="black", offset = 0.4, barcolor=NA, fontsize = 10) +
  
  geom_hilight(node=96, fill="indianred", alpha=0.6, extend = 1.09) + # LLIV
  geom_cladelab(node=96, label="LLIV", textcolor="black", offset = 0.75, barcolor=NA, fontsize = 10) +
  
  geom_hilight(node=c(24), fill="royalblue4", alpha=0.6, extend = 0.903) + # LLVII (is paraphyletic)
  geom_hilight(node=c(25), fill="royalblue4", alpha=0.6, extend = 0.8908) + # LLVII
  geom_cladelab(node=24, label="LLVII", textcolor="black", offset = 0.6, barcolor=NA, fontsize = 10) +
  
  geom_hilight(node=88, fill= "wheat3", alpha=0.6, extend = 0.63) + # LLVIII
  geom_cladelab(node=88, label="LLVIII", textcolor="black", offset = 0.4, barcolor=NA, fontsize = 10) +
  
  geom_hilight(node=103, fill= "grey", alpha=0.6, extend = 1.12) + # Synechococcus  
  geom_cladelab(node=103, label="Synechococcus", textcolor="black", offset = 0.5, barcolor=NA, fontsize = 10) +
  
  geom_tree() + 
  geom_tiplab(size = 4) +
  theme_tree()

# save as PNG
ggsave("circular_lab_strains_tree.png", 
       plot = get_last_plot(),
       width = 20,
       height = 20,
       units = "in",
       dpi = 300)

# save as SVG
ggsave("circular_lab_strains_tree.svg", 
       plot = get_last_plot(),
       width = 20,
       height = 20,
       units = "in",
       dpi = 300)


# Plot a rectangular phylogram with labeled clades
ggtree(rert_tree, aes(x, y), layout = "rectangular") + 
  
  geom_hilight(node=76, fill="forestgreen", alpha=0.6, extend = 0.56) + # HLI
  geom_cladelab(node=76, label="HLI", textcolor="black", offset = 0.35, barcolor=NA) +
  
  geom_hilight(node=62, fill="goldenrod", alpha=0.6, extend = 0.5) + # HLII
  geom_cladelab(node=62, label="HLII", textcolor="black", offset = 0.3, barcolor=NA) +
  
  geom_hilight(node=78, fill="steelblue", alpha=0.6, extend = 0.78) + # LLI
  geom_cladelab(node=78, label="LLI", textcolor="black", offset = 0.5, barcolor=NA) +
  
  geom_hilight(node=89, fill="plum4", alpha=0.6, extend = 0.84) + # LLII/III
  geom_cladelab(node=89, label="LLII/III", textcolor="black", offset = 0.5, barcolor=NA) +
  
  geom_hilight(node=96, fill="indianred", alpha=0.6, extend = 1.3) + # LLIV
  geom_cladelab(node=96, label="LLIV", textcolor="black", offset = 0.75, barcolor=NA) +
  
  geom_hilight(node=c(24,25), fill="royalblue4", alpha=0.6, extend = 1.1) + # LLVII
  geom_cladelab(node=24, label="LLVII", textcolor="black", offset = 0.75, barcolor=NA) +
  
  geom_hilight(node=88, fill= "wheat3", alpha=0.6, extend = 0.83) + # LLVIII
  geom_cladelab(node=88, label="LLVIII", textcolor="black", offset = 0.5, barcolor=NA) +
  
  geom_hilight(node=103, fill= "grey", alpha=0.6, extend = 1.33) + # Synechococcus  
  geom_cladelab(node=103, label="Synechococcus", textcolor="black", offset = 0.5, barcolor=NA) +
  geom_tree() + 
  theme_tree() +
  geom_tiplab(size = 2.5) + 
  geom_rootedge(rootedge = 0.01)


## Save as PNG ## 
ggsave("rectangular_lab_strains_tree.png", 
       plot = get_last_plot(),
       width = 20,
       height = 20,
       units = "in",
       dpi = 300)

## Save as SVG ##
ggsave("rectangular_lab_strains_tree.svg", 
       plot = get_last_plot(),
       width = 20,
       height = 20,
       units = "in",
       dpi = 300)
