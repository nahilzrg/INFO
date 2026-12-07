from OUTILS.match import action_offensive, simulation_de_but, mettre_a_jour_poule

def page21(gameState: dict) -> int:
    res:int = -2
    buts_adverse = 0
    buts_france = 0

    print("=== MATCH ===")
    print("Le match commence !")

    for i in range(2):
        resultat = simulation_de_but(70)
        if resultat == 1:
            buts_adverse += 1
    
    for i in range(3):
        resultat = simulation_de_but(80)
        if resultat == 1:
            buts_france += 1

    print("===Mi-temps===")
    print(f"Score à la mi-temps : France {buts_france} - {buts_adverse} Norvège")
    print("===Fin de la mi-temps===")

    print("85ème minture, Zidane te fais entrer sur le terrain !")
    print("Quelques supporters sifflent encore ton nom. Tu as 1 grosses occasions dans ce match !\n")

    for i in range(1):
        print(f"--- Action {i + 1}/1 ---")
        resultat = action_offensive(gameState)
        if resultat == 1:
            buts_france += 1

    for i in range(1):
        resultat = simulation_de_but(70)
        if resultat == 1:
            buts_adverse += 1

    print(f"\nFIN DU MATCH : France {buts_france} - {buts_adverse} Norvège")
    gameState["matchs_joues"] += 1
    mettre_a_jour_poule(gameState["poule"], "France", buts_france, "Norvège", buts_adverse)
    res = 23
    
    return res