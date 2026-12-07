from OUTILS.entrainement import entrainement
from OUTILS.match import pret_pour_le_match
from OUTILS.utile import suivant
import random

def page16(gameState :dict) -> int :
    res =-2

    print("\n=== PREPARATION : FRANCE - NORVEGE ===")
    print("Prochain match dans 2 jours : la Norvège.\n")
    choix = int(input("Que fais-tu ? 1. Faire un entrainement   2. Séance vidéo avec Zidane   3. Scéance dédicasse > "))
    if choix == 1:
        print("=== ENTRAINEMENT ===")
        entrainement(gameState)
        blessure = random.randint(1,10)
        suivant()
        if blessure == 1:
            print("Pendant l'entrainement, Rabiot t'as taclé violament et tu t'es blessé ! Le staff technique ne veule pas prendre de risque.")
            print("Tu ne peux pas participer au match contre la norvège")
            pret_pour_le_match()
            res = 22
        gameState['confiance'] += 10
        res = 17

    elif choix == 2:
        print("Tu analyses la défense norvégienne avec Zidane. Il apprécie ton sérieux.")
        gameState["confiance"] += 14
        gameState["passe"] += 3
        suivant()
        res = 17

    elif choix == 3:

        if gameState["popularite"] >= 15:
            print("Les supporters commencent enfin à demander des othographes !")
            gameState["popularite"] += 10
            gameState["confiance"] += 4
        else:
            print("Ils restent méfiants, mais apprécient ta venue.")
            gameState["popularite"] += 7
            gameState["confiance"] += 2
        suivant()
        res = 17

    else:
        print('Choix invalide.')
        res = 16

    return res