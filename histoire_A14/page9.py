from OUTILS.utile import titu

def page9(gameState: dict) -> int:
    
    res = -2
    
    print("=== JOUR DE MATCH ===")
    print("Zidane annonce le onze de départ...")
    titulaire = titu(gameState)  

    if titulaire == 0:
        print("Vous êtes titulaire !")
        print("=== DEBUT DU MATCH : FRANCE - SENEGAL ===")
            
        print("=== MI-TEMPS :  ===")
        
    else:
        print("Vous n'êtes malheureusement pas titulaire ! Il vous fera peut être entrer pendant le match.")
        if titulaire == 45:
            print("Zidane vous fait rentrer à la mi-temps ! ")
            res = 10
            
        elif titulaire == 60:
            print("Zidane ne vous fait pas rentrer a la mi-temps mais te prépare a l'échauffement.")
            res = 11
            
        elif titulaire == 85:
            print("Zidane ne vous fait pas rentrer a la mi-temps mais te dit que tu auras du temps de jeu.")
            res = 12
        
        elif titulaire == 90:
            print("Zidane te dit que tu ne rentreras pas du match. Essaye d'améliorer sa confiance en toi")
            res = 14
        else:
            print("Choix invalide.")
            res = 9
            
    return res
             
    
    
   
    