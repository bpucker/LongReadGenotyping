# LongReadGenotyping
This repository describes the workflow for genotyping of (_A. thaliana_) mutants via ONT long-read sequencing.


## 1: ONT sequencing
See [Plant Genome Sequence Cookbook](https://doi.org/10.1186/s12864-026-12623-z) for the latest instructions


## 2: T-DNA analysis with loreta
T-DNA insertions can be analyzed via [loreta](https://github.com/nkleinbo/loreta) as previously described for [GABI-Kat mutant lines](https://doi.org/10.1186/s12864-021-07877-8).

## 3: Read mapping and variant calling
Mapping of ONT long-reads can be conducted with [minimap2](https://github.com/lh3/minimap2).

Variant calling based on the read mapping can be conducted with [Clair3](https://github.com/HKU-BAL/Clair3).


## 4: Filter SNVs
The variant calling is important for EMS mutants which might have some additional point mutations. Here is a script to restrict the downstream analyses to well-supported variants:

python3 ./clair3_filter.py \
--in xxx.vcf \
--out xxx.clean.vcf \
--snvonly \
--qual 20 \
--mincov 5 \
--maxcov 30


## 5: Variant impact annotation with NAVIP
Run [NAVIP via pbb-tools](https://pbb-tools.de/NAVIP/) to annotate the sequence variants.


## Reference
This repository
