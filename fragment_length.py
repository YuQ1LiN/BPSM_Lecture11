#!/usr/bin/python3
short_DNA="ACTGATCGATTACGTATAGTAGAATTCTATCATACATATATATCGATGCGTTCAT"
print(short_DNA.count("AATTC"))
length1=short_DNA.find("AATTC")
print(length1)
length2=len(short_DNA)-length1
print("The size of first fragment is",length1,"\nThe size of second fragment is ",length2)
