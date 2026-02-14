voyelles= "aiuoey"
lettre=input("tapez une lettre :")
lettre_miniscule=lettre.lower


# se rassurer quee l,utilisateur a tape une lettre et non pa plus 
if lettre_miniscule in voyelles:
        if len(lettre_miniscule)==1:
                 
                if  lettre_miniscule in voyelles:
                     pass
                else:
                    print(f"{lettre} est une consonne" )
        else:
            print(f"{lettre} n, est pas une lettre")
else:
   print( f"{lettre} est trop long pour etre une lettre")




from string import ascii_lowercase