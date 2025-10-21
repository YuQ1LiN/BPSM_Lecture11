#!/usr/bin/python3
short_DNA="ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT"
DNA_A_t=short_DNA.replace("A","t")
DNA_T_a=DNA_A_t.replace("T","a")
DNA_G_c=DNA_T_a.replace("G","c")
DNA_C_g=DNA_G_c.replace("C","g")
DNA_complement=DNA_C_g.upper()
print("The complemen of this DNA sequence is ",DNA_complement)

