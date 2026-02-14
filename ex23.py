heure=float(input ("entrez l,heure : "))
if 6<=heure<=18:
    print("il fait jour")
elif 18<=heure<=24:
    print ("il fait nuit")
elif 1<=heure<=6:
    print("il fait nuit ")
else :
    print("l,heure n,existe pas")