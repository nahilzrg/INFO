import random

def entrainement_tir(gameState: dict) -> None:
    print("=== ENTRAINEMENT TIR === \n")
    choix_tir:int = 0
    for i in range(3):
        while choix_tir not in range(1,4) :
            choix_tir:int = int(input("Où veux tu tirer : 1. A Gauche   2. Au milieu    3. A droite > "))
        choix_gardien: int = random.randint(1, 3)
        if choix_tir == choix_gardien:
            print("Raté ... Le gardien a plongé du bon coté ! \n ")
            gameState["tir"] -= 1
        else:
            chance_rate =  100 - gameState["tir"]
            if random.randint(1, 100) <= chance_rate:
                print("Loupé... T'as raté ton tir !! \n")
                gameState["tir"] -= 1
            else:
                print("BUT ! \n ")
                gameState["tir"] += 3
        choix_tir:int = 0       
    return


def entrainement_passe(gameState: dict) -> None:
    print("=== ENTRAINEMENT PASSE === \n")
    choix_passe:int = 0
    print("Mise en situation : Tu fais un match d'entrainement et le coach vous a mis milieu de terrain pour améliorer tes passes. \n")
    for i in range(3):
        while choix_passe not in range(1,5):
            choix_passe:int = int(input("A qui faire la passe ?   1. A l'ailier (passe lobée)      2. A l'attaquant (passe en profondeur)      3. Au milieu (passe et remise)      4. Au défenseur (passe en retrait) > "))
        choix_adv: int = random.randint(1, 4)
        if choix_passe == choix_adv:    # adv = adversaire
            print("Raté ... L'adversaire a anticipé la passe. \n ")
            gameState["passe"] -= 1
        else:
            chance_rate =  100 - gameState["passe"]
            if random.randint(1, 100) <= chance_rate:
                print("Dommage tu as raté ta passe !! \n ")
                gameState["passe"] -= 1
            else:
                print("Passe réussie ! \n ")
                gameState["passe"] += 4
        choix_passe:int = 0
                
    return
        
                

def entrainement_dribble(gameState: dict) -> None:
    print("=== ENTRAINEMENT DRIBBLE === \n")
    choix_dribble:int = 0
    for i in range(3):
        while choix_dribble not in range(1,5):
            choix_dribble:int = int(input("Quelle dribble faire ?   1. virgule petit pont       2. Arc en ciel        3. Crochet     4. Double contact > "))
        choix_adv: int = random.randint(1, 4)

        if choix_dribble == choix_adv:
            print("Raté ... L'adversaire a récuperé le ballon \n ")
            gameState["dribble"] -= 1

        else:
            chance_rate =  100 - gameState["dribble"]
            if random.randint(1, 100) <= chance_rate:
                print("T'as raté ton geste technique !! \n ")
                gameState["dribble"] -= 1
            else:
                print("Excellent, l'adversaire est tombé \n ")
                gameState["dribble"] += 3
                if choix_dribble == 1 or choix_dribble == 2:
                    gameState["popularite"] += 2
        choix_dribble:int = 0
                
    return
            
            
   
def entrainement_vitesse(gameState: dict) -> None:
    print("=== ENTRAINEMENT VITESSE === \n")
    print("Mise en situation : Tu dois faire un 100 mètres le plus rapidement possible. \n")
    choix_vitesse:int = 0
    for i in range(3):
        while choix_vitesse not in range(1,5):
            choix_vitesse:int = int(input("Quelle temps penses tu faire ?   1. 8 secondes       2. 11 secondes        3. 14 secondes     4. 17 secondes > "))
            
        if choix_vitesse == 1:
            print("Tu as été trop ambiteux même Usain BOLT ne fais pas ça \n")
            gameState["vitesse"] -= 5
            
        elif choix_vitesse == 2:
            if gameState["vitesse"]>80:
                print("Parfait pile poil dans les temps !! \n")
                gameState["vitesse"] += 4
            else:
                print("Loupé !! La prochaine fois vise un peu moins haut. \n")
                gameState["vitesse"] -= 3
                
        elif choix_vitesse == 3:
            if gameState["vitesse"]>60:
                print("Parfait pile poil dans les temps !! \n")
                gameState["vitesse"] += 3
            else:
                print("Loupé !! La prochaine fois vise un peu moins haut. \n")
                gameState["vitesse"] -= 1
                
        else:
            print("On ne va quand même pas te féliciter pour ce temps. Mais bien joué !! \n")
            gameState["vitesse"] += 2
            
        choix_vitesse:int = 0
                
    return 

def entrainement(gameState: dict) -> None:
    
    entrainement_dribble(gameState)
    print("")
    entrainement_passe(gameState)
    print("")
    entrainement_tir(gameState)
    print("")
    entrainement_vitesse(gameState)

    return
    