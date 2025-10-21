#!/usr/bin/python3
short_DNA_sequence="ACTGATCGATTACGTATAGTATTTGCTATCATACATATATATCGATGCGTTCAT"
number_A=int(short_DNA_sequence.count("A"))
print(number_A)
number_T=int(short_DNA_sequence.count("T"))
print(number_T)
length_DNA=len(short_DNA_sequence)
print(length_DNA)
AT_content=100*(number_A+number_T)/length_DNA
print("The A+T content is ",AT_content,"%.")

