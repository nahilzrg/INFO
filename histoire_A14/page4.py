
def page4(gameState: dict) -> int:

    res:int = -2

    print("Suite à cet incident, Zidane veut vous voir.")
    print("=== BUREAU DE ZIDANE ===")
    print("Zidane : 'Nous sommes tous déçus de toi, maintenant tu as trois choix :'\n")
    choix:int = int(input("1. S'excuser et aller à l'entraînement   2. S'excuser et aller voir les supporters   3. Quitter le rassemblement > "))

    if choix == 1:
        print("Zidane : 'Bon choix, j'espère que tu donneras ton maximum sur le terrain.'")
        gameState["confiance"] += 5
        res = 3

    elif choix == 2:
        print("Zidane : 'Ok pas d'entraînement aujourd'hui mais montre-moi que tu es sérieux.'")
        gameState["confiance"] += 2
        res = 6

    elif choix == 3:
        print("Zidane : 'Tu connais la porte de sortie !!'")
        print("Tu quittes Clairefontaine avant même la Coupe du Monde...")
        res = -1

    else:
        print("Choix invalide.")
        res = 4
        
    return res
