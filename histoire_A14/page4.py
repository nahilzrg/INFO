
def page4(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    
    print("Suite a cet incident Zidane veut vous voir.")
    print("=== BUREAU DE ZIDANE ===")
    print("Zidane : 'Nous sommes tous déçus de toi maintenant tu as trois choix :' ")
    
    
    choix: int = int(input("1. S'excuser et aller a l'entrainement      2. S'excuser et aller voir les supporters        3. Quitter le rassemblement "))
    
    if choix == 1:
        print("Zidane : 'Bon choix, j'espere que tu donneras ton maximum sur le terrain'")
        gameState["confiance"] += 5
        res = 3
    
    elif choix == 2:
        print("Zidane : 'Ok pas d'entrainement pour toi aujourd'hui mais j'espère que tu te donneras au maximum' ")
        gameState["confiance"] += 2
        res = 6
    
    elif choix == 3:
        print("Zidane : 'Tu connais la porte de sortie !!' ")
        res = 4 #A changer a la fin du jeu page speciale
    
    else:
        print("Choix invalide")
        res = 4
    
    return res