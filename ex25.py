nombre=float(input("entrez le nombre : "))

if nombre %3==0 :
 print(" le nombre est divisible par 3 ")

elif nombre %5==0 :
 print(" le nombre est divisible par 5 ")

elif nombre % 3 ==0 and nombre % 5 ==0:
 print("le nombre est divisible par 3 et par 5 ")
else :
 print(" le nombre n,est pas divisible par 3 ou par 5")
