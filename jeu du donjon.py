import random

print("""🔥​Bienvenue dans le jeu de rôle \n'Donjon et Dragon🔥'""")

print("Pendant votre aventure vous avez croisé un dragon très spécial...")
print("-"*50)
print("""il ne vous  laissera pas passer, la seule solution c'est...\n\nDE LE BATTRE!\n\n""")

while True :
    choix=input("Êtes-vous assez courageux pour  l'affonter ? (tapez oui / non) :")
    if choix.lower() == "oui":
        print("""\n⚔️⚔️ Quel valeureux guerrier ⚔️⚔️
              
    Voici les règles : 

Vous et votre adversaire avez 50 points de vie.
              
Si vous choisissez d'attaquer, vous infligerez des dégâts entre 5 et 15 points.
Si vous utilisez une potion, votre santé se régénérera entre 15 et 50 points, mais votre tour sera sauté.
PS : vous avez que 3 potions (et oui la vie est dure 🫵)

Que le combat commence !""")
        break
    elif choix.lower() == "non":
        print("""\nBah t'as pas le choix, c'est moi qui décide 🫵😂😂+supplément poule mouillé 
Voici les règles : 

Vous et votre adversaire avez 50 points de vie.

Si vous choisissez d'attaquer, vous infligerez des dégâts entre 5 et 15 points.
Si vous utilisez une potion, votre santé se régénérera entre 15 et 50 points, mais votre tour sera sauté.

PS : vous avez que 3 potions (et oui la vie est dure 🫵)
              
Que le combat commence !""")
        break
    else:
        print("\n\nTapez juste oui ou non, c'est pas compliqué pourtant...\n")


vie1=50
vie2=50
nombre_de_vie=3

while True : 
    
    choix2=input("""Souhaitez-vous attaquer (tapez : 1) ou utiliser une potion (tapez : 2) ? :""")
    degats1=random.randint(5,15)
    degats2=random.randint(5,25)
    potion=random.randint(15,50)
    
    if  choix2!= "1"and choix2!= "2": 
        print("""tape "1" ou "2" c'est pas compliqué pourtant...""")
        
    elif choix2=="1":
        vie1-=degats2
        vie2-=degats1
        print(f"""Vous avez infligé {degats1} de dégâts\nMais vous avez subi {degats2}

Il vous reste {vie1} points de vie et votre adversaire a {vie2}
Il vous reste {nombre_de_vie} potion""")
    
    elif nombre_de_vie==0 :
        print("tu n'as plus de potion, tu ne peux que attaquer😂😂")
     
    elif choix2=="2":
        vie1+=potion
        vie1-=degats2
        nombre_de_vie-=1
        print(f"""'Votre tour saute'\n Vous avez subi {degats2} de dégâts
 Mais vous avez gagné {potion} points de vie donc tu as {vie1} points de vie\n et votre adversaire a {vie2}
Il vous reste {nombre_de_vie} potion""")
    
    
    if vie2<=0 : 
        print("😮​T'a gagné, bien joué💪​")
        break
    
    elif vie1<=0 : 
        print("😭​T'a perdu loooooser😭​")
        break
    

print("\nmerci d'avoir jouée".upper(), "❤️")



   


        
    

