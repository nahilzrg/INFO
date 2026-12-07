from OUTILS.match import afficher_poule, position_france,simulation_de_but, mettre_a_jour_poule
from OUTILS.utile import afficher_stat, suivant, borner_stats


def page30(gameState :dict) -> int:
    res = -2

    print("\n=== Apres match ===")
    suivant()

    buts_norvege = simulation_de_but(70)
    buts_irak = simulation_de_but(45)
    mettre_a_jour_poule(gameState["poule"], "Norvège", buts_norvege, "Irak", buts_irak)
    print("\n=== Résumé ===")
    print(f"Autre match du groupe : Norvège {buts_norvege} - {buts_irak} Irak")

    afficher_poule(gameState["poule"])
    rang = position_france(gameState["poule"])

    if rang == 1 or rang == 2:
        print(f"La France termine {rang}e du groupe I et se qualifie pour les phases finales !")
        gameState["rang_poule"] = rang
        borner_stats(gameState)
        afficher_stat(gameState)
        res = 31

    else:
        print(f"La France termine {rang}e du groupe I et est éliminée dès les poules...")
        afficher_stat(gameState)
        res = -1

    return res