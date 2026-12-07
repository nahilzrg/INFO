from OUTILS.match import simulation_de_but, mettre_a_jour_poule      

def page22(gameState :dict) -> int:
    res = -2
    buts_adverse = 0
    buts_france = 0

    print("=== MATCH ===")
    print("Le match commence !")
            
    for i in range(3):
        resultat = simulation_de_but(70)
        if resultat == 1:
            buts_adverse += 1
    
    for i in range(4):
        resultat = simulation_de_but(80)
        if resultat == 1:
            buts_france += 1

    print(f"\nFIN DU MATCH : France {buts_france} - {buts_adverse} Norvège")

    mettre_a_jour_poule(gameState["poule"], "France", buts_france, "Norvège", buts_adverse)

    res = 23

    return res