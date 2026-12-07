from OUTILS.match import simulation_de_but, mettre_a_jour_poule, afficher_poule
from OUTILS.utile import afficher_stat, borner_stats, suivant

def page23(gameState: dict) -> int:
    res:int = -2

    suivant()
    print("=== Après match ===")
    print("Zidane : 'Il nous reste encore un match. ALLEZ !'")
    print("Zidane : 'Le prochain match contre l'Irak est dans 2 jours. Repos pour tout le monde !!'")

    buts_senegal = simulation_de_but(55)
    buts_irak = simulation_de_but(45)
    mettre_a_jour_poule(gameState["poule"], "Sénégal", buts_senegal, "Irak", buts_irak)
    print("\n=== Résumé ===")
    print(f"Autre match du groupe : Sénégal {buts_senegal} - {buts_irak} Irak")
    borner_stats(gameState)
    afficher_stat(gameState)
    afficher_poule(gameState["poule"])


    res = 24

    return res