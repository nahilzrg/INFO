import random
from OUTILS.utile import afficher_stat, borner_stats,suivant

def page8(gameState: dict) -> int:

    res:int = -2
    print("\n=== INTEGRATION DANS LE GROUPE ===")
    print("Dans la salle commune, Mbappé, Dembélé et Tchouaméni font un toro.")
    print("Dembélé : 'Alors le nouveau, tu viens montrer ce que tu vaux ?'\n")

    choix:int = int(input("1. Faire le toro avec eux   2. Parler tactique avec Mbappé   3. Retourner dans ta chambre > "))

    if choix == 1:
        toro:int = int((gameState["dribble"] + gameState["passe"]) // 2)

        if random.randint(1, 100) <= toro :
            print("\nTu mets deux petits ponts ! Tout le monde t'applaudit et Zidane sourit en passant.")
            gameState["popularite"] += 6
            gameState["confiance"] += 8
            gameState["dribble"] += 2

        else:
            print("\nTu rates ton contrôle, ça rigole bien mais au moins t'es intégré au groupe.")
            gameState["popularite"] += 2
            gameState["confiance"] += 4
        borner_stats(gameState)
        afficher_stat(gameState)
        res = 9

    elif choix == 2:
        print("\nTu discutes des appels de balle avec Mbappé. Il apprécie ton sérieux.")
        gameState["confiance"] += 10
        gameState["passe"] += 3
        gameState["popularite"] += 3
        borner_stats(gameState)
        afficher_stat(gameState)
        res = 9

    elif choix == 3:
        print("\nTu restes dans ton coin. Le groupe te trouve un peu distant...")
        gameState["popularite"] -= 2
        gameState["confiance"] += 1
        borner_stats(gameState)
        afficher_stat(gameState)
        res = 9

    else:
        print("Choix invalide.")
        res = 8

    suivant()
    return res