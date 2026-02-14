note=float(input("entrez la note :"))

if note<10:
    print("insuffisant")
elif 10<=note<=12:
    print("passable")
elif 12<note<=16: # 13 est comprise entre 12 et 16
    print("bien")
elif 16<note<=20: # 17 est comprise entre 16 et 20
    print("excellent")

else:
    print( "la note est invalide")