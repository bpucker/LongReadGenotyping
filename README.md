# LongReadGenotyping
workflow for genotyping of (_A. thaliana_) mutants via ONT long-reads


## 1: ONT sequencing
See Plant Genome Sequence Cookbook for the latest instructions


## 2: T-DNA analysis with loreta


## 3: Read mapping and variant calling
minimap2
clair3

## 4: Filter SNVs
This is important for EMS mutants which might have some additional point mutations

python3 ./clair3_filter.py \
--in xxx.vcf \
--out xxx.clean.vcf \
--snvonly \
--qual 20 \
--mincov 5 \
--maxcov 30


## 5: Variant impact annotation with NAVIP
Run NAVIP via pbb-tools


## Reference
This repository
