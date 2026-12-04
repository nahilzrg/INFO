from OUTILS.utile import titu
from OUTILS.match_1 import match_1

def page9(gameState: dict) -> int:
    
    res = -2
    
    print("\n=== JOUR DE MATCH ===\n")
    print("Zidane annonce le onze de départ...")
    titulaire = titu(gameState)  

    if titulaire == 0:                                                                                         # Cas imposible a ce stade de la partie
        print("Vous êtes titulaire !")
        print("=== DEBUT DU MATCH : FRANCE - SENEGAL ===")
        print("=== MI-TEMPS :  ===")
        
        res = 10
    else:
        print("Vous n'êtes malheureusement pas titulaire ! Il vous fera peut être entrer pendant le match.")
        if titulaire == 45:                                                                                   # Cas imposible a ce stade de la partie
            match_1(gameState)
            print("Zidane vous fait rentrer à la mi-temps ! ")
            print("Suite a la mi-temps, Ousmane se plaint d'une douleur a la cuisse.")
            print("Le regard de Zidane se tourne vers vous.")
            print(f"\{gameState["nom"]}, je compte sur toi.\n")
            
            res = 10
            
        elif titulaire == 60:                                                                                 # Cas imposible a ce stade de la partie
            match_1(gameState)
            print("=== MI-TEMPS :  ===")
            print("Zidane ne vous fait pas rentrer a la mi-temps mais te prépare a l'échauffement.")
            print("60ème minutes, Zidane t'appelle et te fait rentrer sur le terrain.")
            
            res = 10
            
        elif titulaire == 85:
            match_1(gameState)
            print("=== MI-TEMPS :  ===")
            print("Zidane ne vous fait pas rentrer a la mi-temps mais te dit que tu auras du temps de jeu.")
            print("85ème minutes, Zidane t'appelle et te fait rentrer sur le terrain.")
            
            res = 10
        
        elif titulaire == 90:
            match_1(gameState)
            print("Zidane te dit que tu ne rentreras pas du match. Essaye d'améliorer sa confiance en toi")
            print("Malheureusement tu n'as pas été assez convaincant pour le coach. Il a décidé de ne pas vous faire jour pour ce match")
            
            res = 11
            
        else:
            print("Choix invalide.")
            res = 9
            
    return res
             
    
    
   
    