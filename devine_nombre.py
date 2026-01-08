import random
print ("bienvenue au jeux devine le numero")
nombre_secret = random.randint(1,100)
tentatives = 0
Max_tentatives = 0 
while tentatives < Max_tentatives:
    estimation = input ("saisir ton estimation: ")

    if not estimation.isdigit():
        print ("veiller entrer un nombre valide.")
        continue

    estimation = int(estimation)
    tentatives += 1

    if estimation < nombre_secret:
        print ("Trop bas. ")
    elif estimation > nombre_secret:
        print (" Trop élevé. ")
    else:
        print(f"Bravo, Trouvé en {tentatives} tentatives 🎉")
        break
else:
    print (f"Dommage 😢 le nombre était {nombre_secret}") 