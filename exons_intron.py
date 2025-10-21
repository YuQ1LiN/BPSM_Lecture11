#!/usr/bin/python3
DNA_seq="ATCGATCGATCGATCGACTGACTAGTCATAGCTATGCATGTAGCTACTCGATCGATCGATCGATCGATCGATCGATCGATCGATCATGCTATCATCGATCGATATCGATGCATCGACTACTAT"
exon1=DNA_seq[0:63]
exon2=DNA_seq[90:]
coding_seq=str(exon1)+str(exon2)
print("The coding region of the DNA sequence is",coding_seq)

length_cd=len(coding_seq)
length_ori=len(DNA_seq)
percen=int((length_cd/length_ori)*100)
print(percen,"percentage of the DNA sequence is coding.")

intron=DNA_seq[63:90]
intron.lower()
print("The one long sequence is ",str(exon1)+str(intron.lower())+str(exon2))

