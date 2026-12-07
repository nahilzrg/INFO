import random
from OUTILS.utile import afficher_stat, borner_stats
from ASCII.ascii_cage_tir import ascii_cage_tir
from ASCII.ascii_but import ascii_but




def action_offensive(gameState: dict)->int:
    res = 0
    choix=0
    print(f"\nTu as le ballon ! Que veux tu faire ?\n")
    while choix not in range(1, 4):
        choix:int = int(input("1. Passer à un coéquipier   2. Dribbler le défenseur   3. Faire parler sa vitesse > "))
    if choix == 1:
        chance_de_reussite = gameState["passe"]
        if random.randint(1, 100) <= chance_de_reussite:
            print("Passe réussie ! Ton coéquipier se retrouve seul face au gardien !")
            chance_de_reussite = 80        #Chance de but de l'équipe de France
            if random.randint(1, 100) <= chance_de_reussite:
                ascii_but()
                print("Ton coéquipier marque un but !")
                gameState["passe"] += 2
                gameState["popularite"] += 4
                gameState["confiance"] += 2
                gameState["passes_d"] += 1
                res += 1
            else:
                res += 0

        else:
            gameState["confiance"] -= 2
            gameState["passe"] -= 2
            print("Ta passe est interceptée par le défenseur adverse.")
            res += 0

    elif choix == 2:
        chance_de_reussite = gameState["dribble"]
        if random.randint(1, 100) <= chance_de_reussite:
            print("Tu passes le défenseur et te retrouves face au gardien !")
            gameState["dribble"] += 2
            gameState["popularite"] += 4
            but=tir_au_but(gameState)
            if but == 1:
                ascii_but()
                res += 1

        else:
            print("Le défenseur te récupère le ballon.")
            gameState["confiance"] -= 2
            gameState["dribble"] -= 2
            res += 0

    elif choix == 3:
        chance_de_reussite = gameState["vitesse"]
        if random.randint(1, 100) <= chance_de_reussite:
            print("Quelle percée, tu te retrouves face au gardien !")
            gameState["vitesse"] += 2
            gameState["popularite"] += 4
            but=tir_au_but(gameState)
            if but == 1:
                ascii_but()
                res += 1

        else:
            print("Le défenseur t'as rattrapé et te récupère le ballon.")
            gameState["confiance"] -= 2
            gameState["vitesse"] -= 2
            res += 0

    else:
        print("Choix invalide.")
        print("Tu rates ton action offensive... a cause d'un comportement anti-sportif.")
        res = 0
    return res









def tir_au_but(gameState: dict)->int:
    res = 0
    ascii_cage_tir()
    choix_tir:int =int(input("Où tirer ? > "))
    choix_gardien:int = random.randint(1, 6)
    if choix_tir == choix_gardien:
        print("Raté... Le gardien a plongé du bon côté !")
        gameState["tir"] -= 2
        res += 0

    else:
        chance_rate = 100 - gameState["tir"]
        if random.randint(1, 100) <= chance_rate:
            print("Loupé... T'as raté ton tir !")
            gameState["tir"] -= 2
            res += 0
        else:
            gameState["tir"] += 2
            gameState["confiance"] += 5
            gameState["popularite"] += 5
            gameState["buts"] += 1
            print("But ! Le ballon file dans les filets !")
            res += 1

    return res





def simulation_de_but(chance_de_marquer: int)->int:
    res = 0
    buts = int(chance_de_marquer)
    if random.randint(1, 100) <= buts:
        res += 1
        if res ==1:
            buts = int(chance_de_marquer - 20)
        elif res == 2:
            buts = int(chance_de_marquer - 30)

    return res



'''
aide pour les simulations de buts
chance_de_but = {

    "France": 80, 
    "Senegal": 55, 
    "Norvege": 70, 
    "Irak": 45, 
    "Suede": 50, 
    "Paraguay": 60, 
    "Maroc": 65, 
    "Espagne": 85, 
    "Angleterre": 75, 
    "Argentine": 80
    
    }'''




def afficher_poule(poule :dict) -> int:
    classement = trier_poule(poule)
    print("\n=== CLASSEMENT GROUPE I ===")
    print(f"{'Pos':<4} {'Équipe':<12} {'Pts':<5} {'BP':<4} {'BC':<4} {'Diff':<5}")
    print("-------------------------------------")
    pos = 1

    for ligne in classement:
        diff = ligne[2] - ligne[3]
        print(f"{pos:<4} {ligne[0]:<12} {ligne[1]:<5} {ligne[2]:<4} {ligne[3]:<4} {diff:+d}")
        pos += 1
    print("")
    
    return


def mettre_a_jour_poule(poule :dict, equipe1 :str, buts1 :int, equipe2 :str, buts2 :int) -> dict:
    for ligne in poule:
        if ligne[0] == equipe1:
            ligne[2] += buts1
            ligne[3] += buts2
            if buts1 > buts2:
                ligne[1] += 3
            elif buts1 == buts2:
                ligne[1] += 1
        elif ligne[0] == equipe2:
            ligne[2] += buts2
            ligne[3] += buts1
            if buts2 > buts1:
                ligne[1] += 3
            elif buts2 == buts1:
                ligne[1] += 1
    return

def trier_poule(poule :dict) -> int:
    copie = []
    for ligne in poule:
        copie.append([ligne[0], ligne[1], ligne[2], ligne[3]])
    res = []
    n = len(copie)
    indices_utilises = []
    for i in range(n):
        meilleur = -1
        for j in range(n):
            if j not in indices_utilises:
                if meilleur == -1:
                    meilleur = j
                else:
                    pts_j = copie[j][1]
                    pts_m = copie[meilleur][1]
                    diff_j = copie[j][2] - copie[j][3]
                    diff_m = copie[meilleur][2] - copie[meilleur][3]
                    if pts_j > pts_m or (pts_j == pts_m and diff_j > diff_m):
                        meilleur = j
        indices_utilises.append(meilleur)
        res.append(copie[meilleur])
    return res


def position_france(poule :dict) -> int:
    res = 4
    classement = trier_poule(poule)
    for i in range(len(classement)):
        if classement[i][0] == 'France':
            res = i + 1
    return res



def pret_pour_le_match() -> int:
    res=0
    while res != 1:
        res = int(input("\nPrêt pour le match ? 1. Pour continuer > "))
        print("")
    return res

