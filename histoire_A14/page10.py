from OUTILS.match_1 import match_1

def page10(gameState:  dict) -> int:
    res =-2
    
    france = 3
    senegal = 1
    
    print("Dés ton entrer en jeu, l'équipe de France réalise un exelente contre-attaque.")
    print("C'est toi qui a le ballon")
    choix=int(input(" 1. Tu la gardes et montes au cage tout seul     2. Tu fais une passe en profondeur à MBAPPE       3. Tu la gardes et fais parler ta vitesse"))
    if choix==1:
        chance_de_réussite=gameState["dribble"]-50
        if random.randint(1, 100) <= chance_de_réussite:
            gameState["confiance"] += 1
            gameState["popularite"] += 1
            print("Tu as réussi ta progression. Que veut tu faire :")
            choix=int(input(" 1. Faire la passe     2. Frapper"))
            if choix == 1:
                chance_de_réussite=gameState["passe"]-50
                if random.randint(1, 100) <= chance_de_réussite:
                    print("Tu as fais la passe. ")
                    print("Et elle a mené a un but")
                    france = france +1
                    print("France",france,"-",senegal,"Sénégal")
                else :
                    print("Tu as raté ta passe.")
                    
                    
            elif choix == 2:
                chance_de_réussite=gameState["tir"]-50
                if random.randint(1, 100) <= chance_de_réussite:
                    print("Tu as tenté ta chance. ")
                    print("Et elle a mené a un but")
                    gameState["popularite"] += 2
                    gameState["confiance"] += 2
                    france = france +1
                    print("France",france,"-",senegal,"Sénégal")
                else :
                    print("Tu as raté ton tir.")
                    gameState["confiance"] -= 1
            else:
                print("Ton choix est invalide. Tu as gaché ton action pour comportement anti-sportif.")
        else:
            print("Tu as été trop égoiste. Ton équipe perd le ballon. Le coach est furieux")
            gameState["confiance"] -= 1
            gameState["popularite"] -= 1
    elif choix ==2:
        chance_de_réussite=gameState["passe"]-50
        if random.randint(1, 100) <= chance_de_réussite:
            print("Tu as fais la passe. ")
            print("Et elle a mené a un but")
            gameState["popularite"] += 2
            gameState["confiance"] += 2
            france = france +1
            print("France",france,"-",senegal,"Sénégal")
        else :
            print("Tu as raté ta passe. Le coach est énérvé")
            gameState["confiance"] -= 1
        
    elif choix==3:
        chance_de_réussite=gameState["vitesse"]-50:
                    
                    
        else:
            print("Tu as été trop égoiste. Ton équipe perd le ballon. Le coach est furieux")
            gameState["confiance"] -= 1
            gameState["popularite"] -= 1
            
    elif choix==3:
        
    
    else:
        print("Ton choix est invalide. Tu as gaché ton action pour comportement anti-sportif.")
        res = 10
        
    return res


