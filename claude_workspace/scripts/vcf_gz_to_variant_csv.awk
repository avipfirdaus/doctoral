# Fast panel-free VCF -> CSV, one row per variant. Commas inside values (multi-allelic ALT/AC/AF) are turned into ';' so CSV columns never shift.
# Usage (one part per call keeps each run short):
#   zcat F.vcf.gz | cut -f1-8 | awk -v outdir=DIR -v from=1 -v to=500000 -v part=1 -f vcf_gz_to_variant_csv.awk
BEGIN { FS="\t"; split("AC AN AF EAS_AF AMR_AF AFR_AF EUR_AF SAS_AF VT", K, " "); out=sprintf("%s/chr22_variants_part%d.csv", outdir, part)
  printf "\xef\xbb\xbfCHROM,POS,ID,REF,ALT,AC,AN,AF,EAS_AF,AMR_AF,AFR_AF,EUR_AF,SAS_AF,VT,MULTI_ALLELIC,IS_BIALLELIC_SNP\n" > out; seen=0; total=0 }
/^#/ { next }
{ seen++; if (seen<from) next; if (to>0 && seen>to) exit
  delete v; multi="False"; m=split($8, it, ";")
  for (i=1;i<=m;i++) { p=index(it[i],"="); if (p>0) v[substr(it[i],1,p-1)]=substr(it[i],p+1); else if (it[i]=="MULTI_ALLELIC") multi="True" }
  snp = (length($4)==1 && length($5)==1 && $5!="." && index($5,",")==0) ? "True" : "False"
  id=$3; alt=$5; gsub(",",";",id); gsub(",",";",alt)
  line=$1 "," $2 "," id "," $4 "," alt
  for (j=1;j<=9;j++) { x=v[K[j]]; gsub(",",";",x); line = line "," x }
  print line "," multi "," snp > out; total++ }
END { close(out); print "part", part, "rows written:", total }
