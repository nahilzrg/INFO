from OUTILS.match import action_offensive, simulation_de_but, mettre_a_jour_poule

def page27(gameState: dict) -> int:
    res:int = -2
    buts_adverse = 0
    buts_france = 0


    print("=== MATCH ===")
    print("Le match commence !")

    for i in range(3):
        resultat = simulation_de_but(45)
        if resultat == 1:
            buts_adverse += 1
    
    for i in range(3):
        resultat = simulation_de_but(80)
        if resultat == 1:
            buts_france += 1

    print("===Mi-temps===")
    print(f"Score à la mi-temps : France {buts_france} - {buts_adverse} Irak")
    print("===Fin de la mi-temps===")

    print("60ème minture, Zidane te fais entrer sur le terrain !")
    print("Quelques supporters sifflent encore ton nom. Tu as 2 grosses occasions dans ce match !\n")

    for i in range(2):
        print(f"--- Action {i + 1}/2 ---")
        resultat = action_offensive(gameState)
        if resultat == 1:
            buts_france += 1

    for i in range(1):
        resultat = simulation_de_but(45)
        if resultat == 1:
            buts_adverse += 1

    print(f"\nFIN DU MATCH : France {buts_france} - {buts_adverse} Irak")
    gameState["matchs_joues"] += 1
    mettre_a_jour_poule(gameState["poule"], "France", buts_france, "Irak", buts_adverse)
    
    res= 30
    
    return res