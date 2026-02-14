#---------------------------------------------------------------------------------------------#
#                           les jours  de la semaine                                        #
# -------------------------------- avec Dictionnaires python------------------------------------------------------------#

jours={
    1:"Lundi",
    2:"Mardi",
    3:"Mercredi",
    4:"Jeudi",
    5:"Vendredi",
    6:"Samedi",
    7:"Dimanche",
    
}
chiffre= int(input("Taper un chiffre : "))
jour=jours[chiffre]
print(f"le jour numero {chiffre} est {jour}")