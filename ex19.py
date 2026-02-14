temperature=float(input("entrez la temperature de l,eau en celcius "))

if temperature<=0:
    print("l,eau est solide")
elif 1<=temperature<=99:
    print("l'eau est liquide")
elif 99<=temperature<=100:
    print("l'eau est gazeuse")
else:
    print(" veullez entrez la valleur comprise entre 0 et 100")
  