from OUTILS.entrainement import entrainement

def page7(gameState: dict) -> int:
    res = -2
    
    print("Le staff appelle l'équipe pour le premier débrif \n")
    print("=== RASSEMBLEMENT ===")
    print("'Comme vous le savez tous, nous allons affronté le Sénégal, la Norvège et l'Irak durant ces poules.'")
    print("'Je compte sur vous tous pour donner le maximun. Je sais que certain ici ne sont pas annoncé favori pour être titulaire mais il faut y croire.'\n")
    
    print("Que voulez vous faire ? : ")
    choix: int = int(input("1. S'entrainer pour peut être être titulaire     2. S'intégrer au groupe     3. Attendre le jour de match > "))
    if choix == 1:
        print("\nPassons alors a un entrainement puis tu seras directement au jour de match.")
        print("=== ENTRAINEMENT ===")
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