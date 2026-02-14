annee=int(input("entrez l,annee:"))

if (annee %4==0 and annee %100!=0) or (annee% 400==0):
    print(f"l,annee{annee} est une annee bissectrile")
else :
    print(f"l,annee{annee} n,est pas une annee bissectrile")



