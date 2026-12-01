from OUTILS.utile import afficher_stat


def page2(gameState: dict) -> int:
    res = -2
    
    print("Personne en france n'a confiance en vous. Comment réagissez vous à ces critiques ? \n")
     
    choix = int(input(" 1. Partir énervé sans un mot     2. ' Je répondrais par mon jeu '  > "))
    if choix == 1:
        gameState["popularite"] = 0
        res = 4
    elif choix == 2:
        gameState["popularite"] = 5
        res = 3
    else:
        print("Choix non valide")
        res = 2
                
    print("=== FIN DE DONFERENCE DE PRESSE === \n")
    print(f"Suite a la conférence de presse nous vous avons attribué les statistiques suivantes :")
    afficher_stat(gameState)
    
    return res