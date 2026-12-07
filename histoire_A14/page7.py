from OUTILS.entrainement import entrainement

def page7(gameState: dict) -> int:
    res = -2

    print("\nLe staff appelle l'équipe pour le premier débrief.")
    print("\n=== RASSEMBLEMENT ===")
    print("Zidane : 'Nous allons affronter le Sénégal, la Norvège et l'Irak dans cette poule.'")
    print("Zidane : 'Je sais que certains ne sont pas annoncés titulaires, mais il faut y croire.'\n")

    choix:int = int(input("Que fais-tu ? 1. S'entraîner encore   2. S'intégrer au groupe   3. Attendre le jour de match > "))
    
    if choix == 1:
        print("\n=== ENTRAINEMENT ===")
        gameState["confiance"] += 4
        entrainement(gameState)
        res = 9

    elif choix == 2:
        gameState["popularite"] += 2
        res = 8

    elif choix == 3:
        res = 9

    else:
        print("Choix invalide.")
        res = 7

    return res