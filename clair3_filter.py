### Boas Pucker ###
### pucker@uni-bonn.de ###

__version__ = "v0.1"

__usage__ = """ 
					python3 clair3_filter.py (""" + __version__ + """)
					--in <INPUT_FILE>
					--out <OUTPUT_FILE>
					
					optional:
					--snvonly (restricts selection to SNVs) [off]
					--qual <QUALITY_CUTOFF>[20]
					--mincov <MIN_COVERAGE>[80]
					--maxcov <MAX_COVERAGE>[150]
					"""

import os, sys
from operator import itemgetter

# --- end of imports --- #


def main( arguments ):
	"""! @brief run everything """
	
	input_vcf_file = arguments[ arguments.index('--in')+1 ]
	output_vcf_file = arguments[ arguments.index('--out')+1 ]
	
	if '--snvonly' in arguments:
		snv_status = True
	else:
		snv_status = False
	
	if '--qual' in arguments:
		qual_cutoff = int( arguments[ arguments.index('--qual')+1 ] )
	else:
		qual_cutoff = 20
	
	if '--mincov' in arguments:
		min_cov = int( arguments[ arguments.index('--mincov')+1 ] )
	else:
		min_cov = 80
	
	if '--maxcov' in arguments:
		max_cov = int( arguments[ arguments.index('--maxcov')+1 ] )
	else:
		max_cov = 150
	
	
	# --- loading data from input VCF file --- #
	valid_variants = []
	total_counter = 0
	with open( input_vcf_file, "r" ) as f:
		line = f.readline()
		while line:
			if line[0] != "#":
				total_counter += 1
				parts = line.strip().split('\t')
				if parts[6] == "PASS":	#variant entry passed filter
					if parts[3] != parts[4]:	#reference and alternative allele differ
						if float( parts[5] ) > qual_cutoff:
							subparts = parts[9].split(':')
							coverage_depth = int( subparts[2] )
							if subparts[0] in [ "0/1", "1/2" ]:	#not reference allele
								if min_cov <= coverage_depth <= max_cov:
									if snv_status:
										if len( parts[3] ) == 1 and len( parts[4] ) == 1:
											valid_variants.append( { 'chr': parts[0], 'pos': int( parts[1] ), 'ref': parts[3], 'alt': parts[4], 'qual': float( parts[5] ), 'sample': parts[9] } )
									else:
										valid_variants.append( { 'chr': parts[0], 'pos': int( parts[1] ), 'ref': parts[3], 'alt': parts[4], 'qual': float( parts[5] ), 'sample': parts[9] } )
			line = f.readline()
	
	print( str( len( valid_variants ) ) + "/" + str( total_counter ) )
	
	# --- writing valid variants into output file --- #
	with open( output_vcf_file, "w" ) as out:
		out.write( "##fileformat=VCFv4.2\n#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	SAMPLE\n" )
		for var in sorted( valid_variants, key=itemgetter( 'chr', 'pos' ) ):
			out.write( "\t".join( list( map( str, [ var['chr'], var['pos'], ".", var['ref'], var['alt'], var['qual'], "PASS", "F", "GT:GQ:DP:AD:AF", var['sample'] ] ) ) ) + "\n" )


if '--in' in sys.argv and '--out' in sys.argv:
	main( sys.argv )
else:
	sys.exit( __usage__ )
