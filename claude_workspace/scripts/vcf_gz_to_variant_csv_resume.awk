# Resume helper: skips the first `skip` data rows and writes the rest to chr22_variants_part<startpart>.csv
BEGIN { FS="\t"; split("AC AN AF EAS_AF AMR_AF AFR_AF EUR_AF SAS_AF VT", K, " "); out=sprintf("%s/chr22_variants_part%d.csv", outdir, startpart)
  printf "\xef\xbb\xbfCHROM,POS,ID,REF,ALT,AC,AN,AF,EAS_AF,AMR_AF,AFR_AF,EUR_AF,SAS_AF,VT,MULTI_ALLELIC,IS_BIALLELIC_SNP\n" > out; seen=0; total=0 }
/^#/ { next }
{ seen++; if (seen<=skip) next
  delete v; multi="False"; m=split($8, it, ";")
  for (i=1;i<=m;i++) { p=index(it[i],"="); if (p>0) v[substr(it[i],1,p-1)]=substr(it[i],p+1); else if (it[i]=="MULTI_ALLELIC") multi="True" }
  snp = (length($4)==1 && length($5)==1 && $5!="." && index($5,",")==0) ? "True" : "False"
  line=$1 "," $2 "," $3 "," $4 "," $5; for (j=1;j<=9;j++) line = line "," v[K[j]]
  print line "," multi "," snp > out; total++ }
END { close(out); print "total records seen:", seen, " rows written:", total }
