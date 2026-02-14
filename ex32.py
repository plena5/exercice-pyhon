heure=int(input("entrez l,heure :") )
min=int(input("entrez les minutes :"))
sec=int (input("entrez les secondes :"))

if 0<=heure<=23 and 0<=min<=59 and 0<=sec<=59:
    print("l,heure est valide")

else:
    print (" l,heure n'est pas valide")