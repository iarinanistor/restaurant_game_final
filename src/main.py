# -*- coding: utf-8 -*-

# Nicolas, 2024-02-09
from __future__ import absolute_import, print_function, unicode_literals

import random 
import numpy as np
import sys
from itertools import chain


import pygame

from pySpriteWorld.gameclass import Game,check_init_game_done
from pySpriteWorld.spritebuilder import SpriteBuilder
from pySpriteWorld.players import Player
from pySpriteWorld.sprite import MovingSprite
from pySpriteWorld.ontology import Ontology
import pySpriteWorld.glo

from search.grid2D import ProblemeGrid2D
from search import probleme








# ---- ---- ---- ---- ---- ----
# ---- Main                ----
# ---- ---- ---- ---- ---- ----

game = Game()

def init(_boardname=None):
    global player,game
    name = _boardname if _boardname is not None else 'restaurant-map2'
    #game = Game('./Cartes/' + name + '.json', SpriteBuilder)
    game = Game('Cartes/' + name + '.json', SpriteBuilder)
    game.O = Ontology(True, 'SpriteSheet-32x32/tiny_spritesheet_ontology.csv')
    game.populate_sprite_names(game.O)
    game.fps = 999  # frames per second
    game.mainiteration()
    player = game.player


def main(choix_resto_all, strat_A, strat_others, jour = 0):
    """
    Fonction principale pour exécuter la simulation du jeu.

    Args:
        choix_resto_all (array): liste des restaurants choisis par les joueurs à chaque partie.
        strat_A (str) : stratégie choisie par le joueur A.
        strat_others (str) : stratégie choisie par les autres joueurs.
        jour (int): jour actuel de la simulation. Par défaut, 0.
        
    Returns:
        tuple: tuple contenant la liste des scores des joueurs et la liste des restaurants choisis.
    """

    #for arg in sys.argv:
    iterations = 40 # nb de pas max par episode
    if len(sys.argv) == 2:
        iterations = int(sys.argv[1])
    print ("Iterations: ")
    print (iterations)

    init()

    
    #-------------------------------
    # Initialisation
    #-------------------------------
    
    nb_lignes = game.spriteBuilder.rowsize
    nb_cols = game.spriteBuilder.colsize
    assert nb_lignes == nb_cols # a priori on souhaite un plateau carre
    lMin=2  # les limites du plateau de jeu (2 premieres lignes utilisees pour stocker les objets)
    lMax=nb_lignes-2
    cMin=2
    cMax=nb_cols-2
   
    
    players = [o for o in game.layers['joueur']]
    nb_players = len(players)

    pos_restaurants = [(3,4),(3,7),(3,10),(3,13),(3,16)] # 5 restaurants positionnes
    nb_restos = len(pos_restaurants)
    capacity = [1]*nb_restos
    
    # Dictionnaire key = position du resto, value = numéro du resto
    dict_restos = {pos_restaurants[i]: i for i in range(nb_restos)}

    
    
    print("Jour n°", jour)
    print("Choix précédents des joueurs :", choix_resto_all)

    coupe_files = [o for o in game.layers["ramassable"]] # a utiliser dans le cas de la variante coupe-file
    nb_coupe_files= len(coupe_files)

    # Stratégies choisies par les 8 joueurs (joueurA a la stratégie A et tous les autres ont la B)
    joueurA = 0         # numéro du joueur
    A = strat_A
    B = strat_others
    
    strats_joueurs = []
    for p in range(0, nb_players):
        if p == joueurA:
            strats_joueurs.append(A)
        else:
            strats_joueurs.append(B)
            
    print("Stratégies choisies :", strats_joueurs)
    
    # Strat stochastique : Distribution de probabilité stochastique des restaurants
    proba_restos = strat_stochastique_probas(nb_restos)
    if A == "strat_stochastique" or B == "strat_stochastique": # Ne s'affiche que si c'est utile
        print("Distribution stochastique :", proba_restos)

    #-------------------------------
    # Fonctions permettant de récupérer les listes des coordonnées
    # d'un ensemble d'objets ou de joueurs
    #-------------------------------
    
    def item_states(items):
        # donne la liste des coordonnees des items
        return [o.get_rowcol() for o in items]
    
    def player_states(players):
        # donne la liste des coordonnees des joueurs
        return [p.get_rowcol() for p in players]
    
   
    #-------------------------------
    # Rapport de ce qui est trouve sur la carte
    #-------------------------------
    print("lecture carte")
    print("-------------------------------------------")
    print('joueurs:', nb_players)
    print("restaurants:",nb_restos)
    print("lignes:", nb_lignes)
    print("colonnes:", nb_cols)
    print("coup_files:",nb_coupe_files)
    print("-------------------------------------------")

    #-------------------------------
    # Carte demo 
    # 8 joueurs
    # 5 restos
    #-------------------------------
    
        
    #-------------------------------

    #-------------------------------
    # Fonctions definissant les positions legales et placement aléatoire
    #-------------------------------

    
    def legal_position(pos):
        row,col = pos
        # une position legale est dans la carte et pas sur un objet deja pose ni sur un joueur ni sur un resto
        return ((pos not in item_states(coupe_files)) and (pos not in player_states(players)) and (pos not in pos_restaurants) and row>lMin and row<lMax-1 and col>=cMin and col<cMax)
    
    def draw_random_location():
        # tire au hasard un couple de positions permettant de placer un item
        while True:
            random_loc = (random.randint(lMin,lMax),random.randint(cMin,cMax))
            if legal_position(random_loc):
                return(random_loc)

    def players_in_resto(r):
        """
        :param r: id of the resto
        :return: id of players in resto
        """
        are_here = []
        pos = pos_restaurants[r]
        for i in range(0,nb_players):
            if players[i].get_rowcol() == pos:
                are_here.append(i)
        return are_here

    def nb_players_in_resto(r):
        """
        :param r: id of resto
        :return: int number of players currently here
        """
        return len(players_in_resto(r))

    #-------------------------------
    # On place tous les coupe_files du bord au hasard
    #-------------------------------
                    
    for o in coupe_files:
        (x1,y1) = draw_random_location()
        o.set_rowcol(x1,y1)
        game.mainiteration()

    #-------------------------------
    # On place tous les joueurs au hasard sur la ligne du bas
    #-------------------------------

    y_init = [3,5,7,9,11,13,15,17]
    x_init = 18
    random.shuffle(y_init)
    for i in range(0,nb_players):
        players[i].set_rowcol(x_init,y_init[i])
        game.mainiteration()

    ################################################STRATEGIES##############################################
    
    # -------------------------------
    # Strategie aleatoire
    # -------------------------------

    def strat_alea(p): 
        return pos_restaurants[random.randint(0, nb_restos-1)]
   
    # -------------------------------
    # Strategie têtu : Aller toujours au même restaurant
    # -------------------------------

    def strat_tetu(p):
        return pos_restaurants[i % nb_restos]
    
    # -------------------------------
    # Strategie stochastique : Choisir selon une distribution de probabilité fixe
    # -------------------------------
    
    def strat_stochastique(p):        
        return random.choices(pos_restaurants, weights = proba_restos, k = 1)[0]      
    
    # -------------------------------
    # Strategie greedy : Tester les restaurants et choisir le premier sous un seuil
    # -------------------------------

    def preferences_greedy(nb_player, pos_restaurants):
        """ Génère une liste de préférences aléatoire pour chaque joueur """
        res = [random.sample(pos_restaurants, len(pos_restaurants)) for _ in range(nb_player)]
        return res
    
    SEUIL = 1

    def strat_greedy(p):
        """
        Stratégie Greedy qui choisit le premier restaurant sous le seuil
        en suivant la liste de préférences individuelle du joueur p.
        """
    

        # Recherche d'un restaurant valide (occupation ≤ SEUIL * capacité)
        for resto in pref_greedy[p]:
            resto_index = pos_restaurants.index(resto)  # Trouver l'index du restaurant
            if occupation_restos[resto_index] < SEUIL :
                occupation_restos[resto_index] += 1  # Mise à jour du nombre de joueurs
                return resto

        # Si aucun resto ne respecte le seuil, choisir le premier de la liste
        resto_fallback = pref_greedy[p][0]
        resto_fallback_index = pos_restaurants.index(resto_fallback)
        occupation_restos[resto_fallback_index] += 1
        return resto_fallback

    # -------------------------------
    # Strategie fictitious play : Prédire les actions des autres joueurs et choisir le meilleur restaurant en fonction des choix passés
    # -------------------------------
    
    def strat_fictitious_play(p):
        # Première partie, on passe à une stratégie aléatoire au départ
        if jour == 0:
            return strat_alea(p)
        
        # Initialisation : tableau des probabilités de choix de chaque restaurant par rapport aux précédents choix des autres joueurs
        proba_fictitious_restos = [0]*nb_restos

        # Contabiliser les choix des autres joueurs en les additionnant
        for j in range(nb_players):
            if j != p:  # Pour ne pas contabiliser les probabilités du joueur actuel
                for r in range(nb_restos):
                    proba_fictitious_restos[r] += choix_resto_all[j][r]
        
        # Normaliser les résultats pour obtenir des probabilités en divisant par la somme totale et la capacité
        total_choices = sum(proba_fictitious_restos)
        for r in range(nb_restos):
            proba_fictitious_restos[r] /= capacity[r] * total_choices
                
        # Choix du restaurant avec la probabilité la plus faible (donc celui avec le plus de place libre : ratio moins visité et capacité)
        chosen_restaurant = proba_fictitious_restos.index(min(proba_fictitious_restos))
        
        return pos_restaurants[chosen_restaurant]
    
    # -------------------------------
    # Stratégie Regret Matching Dynamique : 
    # Chaque joueur ajuste ses choix en fonction des regrets accumulés sur les décisions passées.
    # 1. Initialisation : Chaque joueur garde en mémoire les regrets pour chaque restaurant.
    # 2. Mise à jour des regrets : À la fin de chaque journée, chaque joueur compare son score obtenu 
    #    avec le score qu'il aurait pu obtenir dans les autres restaurants.
    # 3. Choix du restaurant : Le joueur sélectionne un restaurant avec une probabilité 
    #    proportionnelle aux regrets positifs accumulés.
    # 4. Adaptation : Au fil du temps, les joueurs privilégient les restaurants où ils auraient eu de 
    #    meilleurs scores dans le passé, tout en gardant une exploration possible.
    # -------------------------------
    
    def strat_regret_matching(p):
        """Stratégie de regret matching dynamique pour le joueur p."""
        
        # Étape 1 : Calculer la stratégie en fonction des regrets positifs
        posRegret = {r: max(0, regrets[p][r]) for r in range(nb_restos)}
        # print("!!!!!!!!!!!!!!!!!!!!!!!")
        # print(regrets[p])
        total = sum(posRegret.values())
        #print("!!!!!!!!!!!!!!!!!!!!!!!")
        # print(regret

        if total == 0:
            # Si tous les regrets sont à zéro, choisir uniformément
            proba_restos = [1/nb_restos] * nb_restos
        else:
            # Sinon, distribuer les probabilités proportionnellement aux regrets
            proba_restos = [posRegret[r] / total for r in range(nb_restos)]

        # Étape 2 : Choisir un restaurant selon la distribution
        print("!!!!!!!!!!!!!!!!!!!!!!!")
        print(proba_restos)
        print(pos_restaurants)
        resto_indices = list(range(len(pos_restaurants)))  # Liste des indices [0, 1, 2, 3, 4]
        chosen_index = np.random.choice(resto_indices, p=proba_restos)  # Choix basé sur les probabilités
        chosen_resto = pos_restaurants[chosen_index]  # Récupère les coordonnées (x, y)
        print(chosen_resto)
        return chosen_resto
    
    def update_regrets(tab_joueurs, regrets):
        """Met à jour les regrets après une journée de jeu."""
        for p in range(nb_players):
            actual_score = tab_joueurs[p]  # Score réel du joueur avec son choix
            for r in range(nb_restos):
                # Simuler le score si le joueur avait choisi un autre resto
                simulated_score = calcul_points_simule(p, r)
                regrets[p][r] += simulated_score - actual_score
        
    
    def calcul_points_simule(joueur, resto):
        """Simule le score du joueur s'il avait choisi un autre restaurant."""
        # Hypothèse : Tous les autres joueurs gardent leur choix actuel
        ancienne_valeur = choix_resto[joueur]  # Sauvegarde
        choix_resto[joueur] = pos_restaurants[resto]
        score_simule = calcul_points()[joueur]
        choix_resto[joueur] = ancienne_valeur  # Restauration
        return score_simule
    
    # -------------------------------
    # Strategie rational learning : bayesian learning
    # Chaque joueur met à jour ses croyances sur les choix des autres joueurs en fonction des choix passées
    # -------------------------------
    
    def strat_rational_learning(p):
        # Initialisation des croyances du joueur sur les choix des autres joueurs (uniforme au départ)
        beliefs = [[1/nb_restos]*nb_restos for _ in range(nb_players)]

        # Mise à jour des croyances
        for j in range(nb_players):
            if j != p:  # Ne pas mettre à jour les croyances sur soi-même
                for r in range(nb_restos):
                    h = choix_resto_all[j][r] # historique des choix du joueur j
                    # P(s|h) : probabilité de choisir le restaurant r sachant l'historique h
                    # h + 1 afin d'éviter les probabilités nulles et nb_restos pour la normalisation et éviter les divisions par 0
                    beliefs[j][r] = (h + 1) / (sum(choix_resto_all[j]) + nb_restos)

        # Calcul de l'utilité espérée pour chaque restaurant
        utilities = []
        for r in range(nb_restos):
            # Utilité espérée = somme des croyances pondérées par les capacités des restaurants
            expected_utility = 0
            for j in range(nb_players):
                if j != p:
                    expected_utility += beliefs[j][r] / capacity[r]
            utilities.append(expected_utility)

        # Choix du restaurant avec la plus petite utilité espérée (moins de monde)
        chosen_restaurant = utilities.index(min(utilities))
        return pos_restaurants[chosen_restaurant]


    ######################################## FIN STRATEGIEs #############################################################
    
    # Dictionnaire pour stocker les noms des stratégies
    strategies = {
        "strat_alea": strat_alea,
        "strat_tetu": strat_tetu,
        "strat_stochastique": strat_stochastique,
        "strat_greedy": strat_greedy,
        "strat_fictitious_play": strat_fictitious_play,
        "strat_regret_matching": strat_regret_matching,
        "strat_rational_learning": strat_rational_learning
    }
    
    if strat_A == "strat_regret_matching" or strat_others == "strat_regret_matching" or strat_A == "strat_greedy" or strat_others == "strat_greedy":
        pref_greedy = preferences_greedy(nb_players,pos_restaurants)
        
    path = []    
    choix_resto = []
    occupation_restos = [0] * len(pos_restaurants)
    for p in range(0,nb_players):
        print("Player ", p)
        
        # Choix de la stratégie
        choix = strategies[strats_joueurs[p]](p)
        
        # Mise à jour de proba_restos_all
        num_resto = dict_restos[choix]
        occupation_restos[num_resto] += 1
        choix_resto_all[p][num_resto] += 1
        
        if p == 0:
            print("Choix de A", choix)
                        
        choix_resto.append(choix)
        print("Going to ", choix_resto[p])
        pos_player = (x_init,y_init[p])
        print("Starting from ", pos_player)  

    
    # -------------------------------
    # calcul A* pour chaque joueur
    # -------------------------------

        g = np.ones((nb_lignes, nb_cols), dtype=bool)  # une matrice remplie par defaut a True

        for i in range(nb_lignes):  # on exclut aussi les bordures du plateau
            g[0][i] = False
            g[1][i] = False
            g[nb_lignes - 1][i] = False
            g[nb_lignes - 2][i] = False
            g[i][0] = False
            g[i][1] = False
            g[i][nb_lignes - 1] = False
            g[i][nb_lignes - 2] = False
        prob = ProblemeGrid2D(pos_player, choix_resto[p], g, 'manhattan')
        path.append(probleme.astar(prob, verbose=False))
        print("Chemin trouvé:", path[p])

    

    #-------------------------------
    # Boucle principale de déplacements 
    #-------------------------------

    for i in range(iterations):
        
        for j in range(0,nb_players):

            # on fait bouger chaque joueur jusqu'à son but
            # en suivant le chemin trouve avec A*

            if i<len(path[j]): # si le joueur n'est pas deja arrive
                (row,col) = path[j][i]
                players[j].set_rowcol(row, col)
                #print("pos joueur:", j,  row, col)
                players[j].ramasse(game.layers)


            # mise à jour du pleateau de jeu
            game.mainiteration()



        # mise à jour du pleateau de jeu
        game.mainiteration()

    # -------------------------------
    # Calcul des scores
    # -------------------------------


    # calcul du nombre de joueurs sur chaque resto

    attendance = [0]*nb_restos
    for r in range(0,nb_restos):
        attendance[r]=nb_players_in_resto(r)

    print(attendance)


    # Calcul du service et points
     
    def calcul_points():
        tab_joueurs: list = [0]*nb_players
        pos_coupe_files: list = [o.get_rowcol() for o in coupe_files]
        prioritaires_list : list = prioritaires(list_prioritaire(nb_players))
        print("Positions des coupe files", pos_coupe_files)
        
        for r in range(0,nb_restos):
            l_players = players_in_resto(r)
            prioritaires_resto = [x for x in l_players if x in prioritaires_list]
            autres = [x for x in l_players if x not in prioritaires_list]
            # Sélection des joueurs servis
            served = []
            if len(prioritaires_resto) >= capacity[r]:
                served = random.sample(prioritaires_resto, capacity[r])  # Choix aléatoire parmi eux
            else:
                served.extend(prioritaires_resto)  # Tous les prioritaires sont servis
                places_restantes = capacity[r] - len(prioritaires_resto)
                
                if places_restantes > 0 and len(autres) > 0:
                    served.extend(random.sample(autres, min(places_restantes, len(autres))))  # Choix aléatoire des non-prioritaires restants
        
            for joueur in served:
                tab_joueurs[joueur] += 1
        
        return tab_joueurs
    
    def list_prioritaire(nb_players):
        prioritaires = [0]*nb_players   # 1 si player p est prioritaire, 0 sinon
        for p in range(nb_players):
            if players[p].inventory:
                prioritaires[p] = 1
        return prioritaires
    
    def prioritaires(list_prioritaire):
        prioritaires = []
        for p in range(len(list_prioritaire)):
            if list_prioritaire[p]==1:
                prioritaires.append(p)
        return prioritaires            
    
    tab_joueurs = calcul_points()
    if strat_A == "strat_regret_matching" or strat_others == "strat_regret_matching":
        update_regrets(tab_joueurs,regrets)
    print("Points des joueurs", tab_joueurs)
    print("Prioritaires:", prioritaires(list_prioritaire(nb_players)))
    pygame.quit()
    
    return tab_joueurs, choix_resto_all

    
    
    #-------------------------------
    
# Stratégie stochastique : vecteur fixe pour chaque journée
def strat_stochastique_probas(nb_restos):
    # Distribution de probabilité fixe des restaurants
    proba_restos = []
    somme_proba = 0
    for i in range(0, nb_restos):
        proba = round(random.uniform(0, 1-somme_proba), 2)
        if i == nb_restos-1: # Pour le dernier resto, afin que la somme des probas soit égale à 1
            proba = round(1-somme_proba, 2)
        proba_restos.append(proba)
        somme_proba += proba
    
    return proba_restos

if __name__ == '__main__':
    """
    Le jeu va s'itérer durant un certain nombre de jours arbitraire ici.
    À la fin, le programme va renvoyer le tableau des scores des joueurs (l'indice du tableau correspond à leur id).
    """
    nbJours: int = 5
    
    list_strats: list = ["strat_alea", "strat_tetu", "strat_stochastique", "strat_greedy", "strat_fictitious_play", "strat_regret_matching", "strat_rational_learning"]
    #list_strats: list = [ "strat_greedy", "strat_fictitious_play", "strat_regret_matching", "strat_rational_learning"]

    nomFichier: str = "results.txt"

    
    
    # Écriture dans le fichier (matrice Markdown)
    with open(nomFichier, "a") as fichier:
        fichier.write("$$ \n \\left(\\begin{array}{cccc}\n")
        fichier.write("nb iters & strat A & strat others & scores \\\\\n")
    
        for strat_A in list_strats: 
            all_scores = []
            for strat_others in list_strats:   
                scores_mean = []
                # 20 itérations pour chaque combinaison de stratégies
                for i in range(0, 20):
                    # Initialisation de choix_resto_all
                    choix_resto_all = [[0]*5 for _ in range(8)]

                    # Initialisation des regrets pour chaque joueur et chaque restaurant
                    if strat_A == "strat_regret_matching" or strat_others == "strat_regret_matching":
                        regrets = {p: {r: 0 for r in range(len(choix_resto_all[0]))} for p in range(len(choix_resto_all))}

                    tab_joueurs_all, choix_resto_all = main(choix_resto_all, strat_A, strat_others, 0)
                    
                    # Calcul du score des joueurs au bout de nbJours jours et stockage des restaurants choisis par les joueurs
                    for j in range(1, nbJours):
                        if strat_A == "strat_regret_matching" or strat_others == "strat_regret_matching":
                            print("###############REGRETS")
                            print(regrets)
                            
                        tab_joueurs, choix_resto_all = main(choix_resto_all, strat_A, strat_others, j)
                        tab_joueurs_all = [x + y for x, y in zip(tab_joueurs, tab_joueurs_all)]
                        
                    print(f"Score des joueurs au bout de {nbJours} jours : {tab_joueurs_all}")
                    print(f"Restaurants choisis par les joueurs au bout de {nbJours} jours : {choix_resto_all}")
                    scores_mean.append(tab_joueurs_all)
                scores_mean = [sum(scores) / len(scores) for scores in zip(*scores_mean)]
                
                
                all_scores.append(scores_mean)

                
                # Écriture des résultats dans le fichier
                # Transformations du nom des stratégies pour que ça fonctionne bien dans le markdown
                strat_md = {
                 "strat_alea": "aleatoire",
                "strat_tetu": "tetu",
                "strat_stochastique": "stochastique",
                "strat_greedy": "greedy",
                "strat_fictitious_play": "fictitious play",
                "strat_regret_matching": "regret matching",
                "strat_rational_learning": "rational learning"
                }
                fichier.write(f"{nbJours} & {strat_md[strat_A]} & {strat_md[strat_others]} & {tab_joueurs_all} \\\\\n")
            
            mean_scores = [round(sum(scores) / len(scores), 2) for scores in zip(*all_scores)]
            # Comparaison de la moyenne de la stratégie A vs toutes les autres
            fichier.write(f"{nbJours} & {strat_md[strat_A]} & tous les autres & {mean_scores} \\\\\n")
            
        # Calcul de la moyenne des scores par colonne
        scores_array = np.array(all_scores)
        moyenne_scores = [round(score, 2) for score in np.mean(scores_array, axis=0).tolist()]

        # Écriture de la moyenne dans le fichier
        fichier.write(f"\\hline\n Moyenne & - & - & {moyenne_scores} \\\\\n")
        fichier.write("\\end{array}\\right) \n $$\n")