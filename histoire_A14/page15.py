from OUTILS.match import simulation_de_but, mettre_a_jour_poule, afficher_poule
from OUTILS.utile import afficher_stat, borner_stats,suivant

def page15(gameState: dict) -> int:
    res = -2


    buts_norvege = simulation_de_but(70)
    buts_irak = simulation_de_but(45)
    mettre_a_jour_poule(gameState['poule'], 'Norvège', buts_norvege, 'Irak', buts_irak)


    print("\n=== CONFERENCE DE PRESSE ===")
    print("\nJournaliste : 'Beaucoup de Français doutaient encore de toi, une réaction ?'\n")
    choix = int(input("1. 'Le plus important c'est l'équipe.'   2. 'J'espère que les critiques ont regardé.'   3. 'Laisser moi plus de temps de jeu.' > "))
    if choix == 1:
        print("Ta réponse calme passe bien auprès du public.")
        gameState["popularite"] += 6
        gameState["confiance"] += 5
        res = 16

    elif choix == 2:
        if gameState["buts"] > 0 or gameState["passes_d"] > 0:
            print("Ta réponse fait le buzz ! Les fans commencent à t'aimer.")
            gameState["popularite"] += 10
            gameState["confiance"] -= 1
        else:
            print("Les gens se moquent sur les réseaux vu que tu n'as pas été décisif...")
            gameState["popularite"] -= 4
            gameState["confiance"] -= 3
        res = 16

    elif choix == 3:
        print("Zidane apprécie ta mentalité.")
        gameState["confiance"] += 9
        gameState["popularite"] += 3
        res = 16

    else:
        print("Choix invalide.")
        res = 14

    suivant()

    print("\n=== Résumé ===")
    print(f"Autre match du groupe : Norvège {buts_norvege} - {buts_irak} Irak")
    borner_stats(gameState)
    afficher_stat(gameState)
    afficher_poule(gameState["poule"])

    return res