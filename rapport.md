# Rapport de projet

## Groupe
* Elise Thomas 21234701
* Iarina Nistor 21210925

## Description des choix importants d'implémentation
**Présentation du code**
La plus grande partie du code est située dans la fonction main, qui permet de lancer le jeu avec les différentes stratégies. Pour comparer les stratégies entre elle, nous avons choisi d'attribuer une stratégie au joueur 0 et une même autre aux 7 joueurs restants. Quatre arguments ont été ajoutés à la fonction main :
- `choix_resto_all` : le tableau des scores des jours précédents (les colonnes sont les joueurs et les lignes les restaurants, et permettent de savoir combien de fois un joueur a choisi un restaurant, utilisé par les stratégies d'apprentissage). 
- `strat_A` : la stratégie du joueur 0.
- `strat_others` : la stratégie des autres joueurs.
- `jour` : le numéro du jour (afin que les stratégies d'apprentissage peuvent savoir si l'on est au jour 0).
Les scores obtenus à la fin de la journée (si le joueur a pu mangé ou non) sont stockés dans un tableau `tab_joueurs` qui est ensuite retourné par la fonction main.

Les tests sont effectués à la suite de la fonction main, écrivant dans un fichier `resultat.txt` les résultats opposant chacune de nos stratégies entre elles sous le format d'une matrice markdown afin de pouvoir être affichée directement dans le rapport. Nous avons choisis de faire une moyenne sur 20 parties de 5 jours chacune pour obtenir des résultats plus significatifs.

**Structures de données**
Afin de stocker les différentes informations nécessaires pour les stratégies, comme les scores des joueurs, nous avons principalement utilisé des arrays étant donné que chaque joueur et chaque restaurant peut être sélectionné par son indice, c'était le plus optimal pour accéder aux informations rapidement.

## Description des stratégies proposées
### Stratégie aléatoire
`strat_alea`:
Cette stratégie consiste à choisir un restaurant de manière totalement aléatoire.

**Fonctionnement de l'algorithme** :
À chaque tour, le joueur sélectionne un restaurant au hasard parmi tous les restaurants disponibles.
L'utilisation de random.randint(0, nb_restos-1) garantit que chaque restaurant a une probabilité égale d'être choisi.

### Stratégie têtu
`strat_tetu`:
La stratégie Têtu est une stratégie simple et déterministe où le joueur choisit toujours le même restaurant, indépendamment des conditions de jeu.

**Fonctionnement de l'algorithme** :
Chaque joueur p suit une règle fixe : il sélectionne un restaurant en fonction de son indice i, modulo le nombre total de restaurants. Cela signifie que le joueur ne s'adapte pas aux changements et ne prend pas en compte l'occupation des restaurants ni les décisions des autres joueurs.

### Stratégie stochastique
`strat_stochastique` :
Choix selon une distribution de probabilité fixe.

**Fonctionnement de l'algorithme** :
La distribution de probabilité des restaurants est calculée en début de chaque journée dans une fonction ``strat_stochastique_probas``, et le choix du restaurant est fait en fonction de cette distribution.

### Stratégie greedy
`strat_greedy`:
La stratégie Greedy (gloutonne) consiste à choisir le premier restaurant disponible en respectant un seuil d'occupation, selon la liste de préférences individuelle du joueur.

**Fonctionnement de l'algorithme** :
Le joueur explore sa liste de préférences (pref_greedy[p]) et il cherche le premier restaurant dont l'occupation est inférieure au seuil défini.
Si un restaurant respecte la contrainte, il est choisi et son occupation est mise à jour. Sinon, si aucun restaurant ne respecte le seuil, le joueur choisit le premier de sa liste, même si sa capacité est dépassée.

### Stratégie fictitious play
`strat_fictitious_play` :
Cette stratégie prédit les actions des autres joueurs en calculant la probabilité qu'ils aillent dans un restaurant en fonction de leurs actions passées, puis sélectionne le restaurant qui a le moins de chance d'être choisi par les autres joueurs. Le gain du joueur peut être désigné par la capacité du restaurant, qui actuellement est fixée à 1 mais est quand-même contabilisé en vue d'éventuels changements de capacité.

**Fonctionnement de l'algorithme** :
Pour ce faire, chaque jour on contabilise les actions passées des autres joueurs dans un tableau ``choix_resto_all`` dont les colonnes sont les joueurs et les lignes les restaurants.
Ensuite, on additionne ces résultats dans ``proba_fictitious_restos`` qui donne, pour chaque restaurant, le nombre de joueuers qui s'y sont rendus précédemment (sans compter le joueur appliquant la stratégie).
Ces résultats sont alors normalisés avec la somme totale des actions des autres joueurs ainsi que la capacité du restaurant pour obtenir les probabilités de choix des restaurants.
Le restaurant choisi est alors celui qui a aura le plus de places libres (soit un ratio entre la capacité du restaurant et sa probabilité d'être choisi).

### Stratégie regret-matching
`strat_regret_matching`:
La stratégie Regret Matching Dynamique permet aux joueurs d'ajuster leurs choix en fonction des regrets cumulés des décisions passées. L'idée principale est que les joueurs ont tendance à choisir plus fréquemment les restaurants pour lesquels ils ont eu un regret positif élevé.

**Fonctionnement de l'algorithme** :
Calcul des regrets positifs :
    Pour chaque restaurant, on évalue le regret du joueur en comparant son score réel avec le score qu'il aurait pu obtenir en choisissant un autre restaurant.
    Seuls les regrets positifs sont pris en compte.

Détermination des probabilités de choix :
    Si tous les regrets sont nuls, le joueur choisit aléatoirement parmi tous les restaurants.
    Sinon, la probabilité de choisir un restaurant est proportionnelle à son regret positif.

Sélection du restaurant :
    Un restaurant est choisi aléatoirement en fonction des probabilités calculées.

Mise à jour des regrets :
    Après chaque tour, les regrets des joueurs sont ajustés en comparant le score obtenu avec les scores potentiels qu'ils auraient pu avoir.


### Stratégie rational learning (bayesian learning)
`strategy_rational_learning` :
Cette stratégie est basée sur l'apprentissage bayésien. Elle suppose que les joueurs ont une croyance sur les stratégies des autres joueurs et met à jour cette croyance en fonction des actions des autres joueurs. Elle choisit le restaurant qui maximise l'espérance de gain (donc ici minimise la probabilité que le restaurant soit choisi).

**Fonctionnement de l'algorithme** :
Au départ, le tableau des croyances appelé ``beliefs`` est initialisé avec des probabilités uniformes.
Ensuite, chaque jour, on met à jour les croyances des autres joueurs en fonction de leurs actions passées. Pour cela, on utilise la formule de Bayes pour mettre à jour les probabilités des choix des autres joueurs en fonction de leurs actions passées. Enfin, on choisit le restaurant qui aura le plus de places libres, comme pour fictitious play.

## Description des résultats
Les résultats ont été obtenus en opposant les différentes stratégies entre elles en faisant une moyenne sur 20 parties de 5 jours chacune. Les scores sont les suivants :
$$ 
 \left(\begin{array}{cccc}
nb iters & strat A & strat others & scores \\
5 & aleatoire & aleatoire & [2, 0, 1, 4, 3, 3, 2, 4] \\
5 & aleatoire & tetu & [5, 2, 1, 0, 0, 0, 2, 0] \\
5 & aleatoire & stochastique & [3, 2, 1, 2, 0, 5, 2, 1] \\
5 & aleatoire & greedy & [4, 3, 4, 2, 3, 3, 5, 1] \\
5 & aleatoire & fictitious play & [0, 2, 4, 4, 2, 4, 5, 4] \\
5 & aleatoire & regret matching & [4, 5, 0, 2, 2, 1, 4, 5] \\
5 & aleatoire & rational learning & [3, 1, 3, 3, 5, 4, 5, 1] \\
5 & aleatoire & tous les autres & [3.24, 2.46, 2.36, 2.68, 2.48, 2.29, 2.37, 2.17] \\
5 & tetu & aleatoire & [2, 3, 4, 4, 2, 1, 2, 2] \\
5 & tetu & tetu & [5, 3, 0, 1, 0, 0, 0, 1] \\
5 & tetu & stochastique & [4, 3, 1, 2, 3, 2, 2, 1] \\
5 & tetu & greedy & [3, 4, 3, 5, 3, 3, 1, 3] \\
5 & tetu & fictitious play & [4, 1, 5, 4, 2, 1, 3, 5] \\
5 & tetu & regret matching & [3, 3, 1, 3, 5, 3, 3, 2] \\
5 & tetu & rational learning & [3, 4, 2, 4, 4, 2, 4, 2] \\
5 & tetu & tous les autres & [3.56, 2.41, 2.41, 2.69, 2.51, 2.2, 2.3, 2.05] \\
5 & stochastique & aleatoire & [4, 2, 4, 3, 3, 1, 2, 2] \\
5 & stochastique & tetu & [2, 1, 0, 2, 0, 2, 0, 0] \\
5 & stochastique & stochastique & [3, 1, 0, 0, 2, 4, 2, 0] \\
5 & stochastique & greedy & [4, 2, 4, 1, 5, 1, 3, 5] \\
5 & stochastique & fictitious play & [2, 1, 4, 3, 2, 5, 2, 4] \\
5 & stochastique & regret matching & [5, 5, 3, 2, 1, 2, 2, 1] \\
5 & stochastique & rational learning & [2, 2, 1, 4, 4, 5, 3, 4] \\
5 & stochastique & tous les autres & [2.66, 2.39, 2.22, 2.49, 2.59, 2.21, 2.41, 2.36] \\
5 & greedy & aleatoire & [5, 2, 3, 0, 2, 4, 3, 1] \\
5 & greedy & tetu & [4, 0, 2, 1, 0, 2, 0, 0] \\
5 & greedy & stochastique & [4, 2, 2, 3, 2, 2, 1, 0] \\
5 & greedy & greedy & [3, 5, 2, 4, 4, 2, 2, 3] \\
5 & greedy & fictitious play & [3, 2, 2, 5, 3, 2, 3, 3] \\
5 & greedy & regret matching & [2, 4, 2, 2, 2, 2, 3, 3] \\
5 & greedy & rational learning & [3, 1, 4, 4, 3, 4, 3, 3] \\
5 & greedy & tous les autres & [3.18, 2.45, 2.16, 2.59, 2.47, 2.4, 2.31, 2.14] \\
5 & fictitious play & aleatoire & [2, 4, 3, 1, 4, 1, 3, 3] \\
5 & fictitious play & tetu & [5, 1, 0, 0, 0, 0, 2, 2] \\
5 & fictitious play & stochastique & [4, 3, 3, 1, 2, 0, 1, 1] \\
5 & fictitious play & greedy & [3, 3, 4, 4, 4, 5, 1, 1] \\
5 & fictitious play & fictitious play & [4, 1, 3, 4, 3, 3, 1, 4] \\
5 & fictitious play & regret matching & [2, 4, 0, 1, 4, 2, 3, 3] \\
5 & fictitious play & rational learning & [3, 2, 3, 4, 5, 3, 2, 3] \\
5 & fictitious play & tous les autres & [3.31, 2.46, 2.47, 2.61, 2.68, 2.26, 2.21, 2.12] \\
5 & regret matching & aleatoire & [2, 2, 3, 3, 2, 3, 3, 4] \\
5 & regret matching & tetu & [5, 0, 1, 2, 0, 1, 0, 1] \\
5 & regret matching & stochastique & [3, 1, 1, 1, 3, 2, 2, 2] \\
5 & regret matching & greedy & [4, 4, 3, 3, 4, 3, 1, 3] \\
5 & regret matching & fictitious play & [3, 4, 3, 0, 2, 4, 4, 4] \\
5 & regret matching & regret matching & [2, 3, 4, 4, 4, 4, 2, 1] \\
5 & regret matching & rational learning & [3, 2, 4, 4, 5, 4, 1, 2] \\
5 & regret matching & tous les autres & [3.19, 2.29, 2.48, 2.65, 2.54, 2.36, 2.2, 2.26] \\
5 & rational learning & aleatoire & [3, 2, 4, 2, 1, 0, 3, 4] \\
5 & rational learning & tetu & [4, 1, 1, 0, 2, 0, 0, 1] \\
5 & rational learning & stochastique & [2, 3, 0, 0, 1, 2, 2, 2] \\
5 & rational learning & greedy & [2, 5, 5, 5, 2, 3, 1, 2] \\
5 & rational learning & fictitious play & [2, 4, 3, 2, 5, 0, 3, 4] \\
5 & rational learning & regret matching & [2, 5, 0, 2, 3, 1, 1, 4] \\
5 & rational learning & rational learning & [4, 5, 3, 4, 4, 2, 1, 2] \\
5 & rational learning & tous les autres & [3.06, 2.44, 2.22, 2.47, 2.69, 2.32, 2.18, 2.38] \\
\hline
 Moyenne & - & - & [3.06, 2.44, 2.22, 2.47, 2.69, 2.32, 2.18, 2.38] \\
\end{array}\right) 
 $$

 ### Objectifs des stratégies  

Chaque stratégie vise à maximiser le score du joueur en prenant en compte :  
- **La concurrence** : éviter les restaurants trop fréquentés.  
- **L’adaptabilité** : s’ajuster aux tendances observées chez les autres joueurs.  
- **L’apprentissage** : utiliser les données des jours précédents pour faire de meilleurs choix.  

Nous allons analyser les différentes stratégies, leurs principes, leurs avantages et inconvénients, ainsi que leurs performances mesurées en simulation.  

---
## Stratégie Aléatoire  

### **Avantages**  
 - **Simplicité** : ne nécessite aucun calcul ni mémorisation.  
 - **Imprévisibilité** : les adversaires ne peuvent pas anticiper les choix.  

### **Inconvénients**  
 - **Mauvaise efficacité** : ne cherche pas à éviter les restaurants surpeuplés.  
 - **Performance inférieure aux stratégies adaptatives**   

### **Résultats observés**  
- **Aléatoire vs Aléatoire** :  
  - Scores : [2, 0, 1, 4, 3, 3, 2, 4]  
  - Chaque joueur choisit au hasard, donc les scores sont dispersés.  
  - Aucun avantage stratégique, la répartition est aléatoire.  

- **Aléatoire vs Têtu** :  
  - Scores : [5, 2, 1, 0, 0, 0, 2, 0]  
  - Têtu choisit toujours le même restaurant, ce qui peut le pénaliser si plusieurs joueurs font le même choix.  
  - Aléatoire peut parfois éviter ces mauvaises situations et obtenir de meilleurs scores.  

- **Aléatoire vs Stochastique** :  
  - Scores : [3, 2, 1, 2, 0, 5, 2, 1]  
  - Stochastique suit une distribution fixe, ce qui peut être un léger avantage.  
  - Aléatoire a plus de variance, parfois gagnant, parfois perdant.  

- **Aléatoire vs Greedy** :  
  - Scores : [4, 3, 4, 2, 3, 3, 5, 1]  
  - Greedy optimise ses choix et évite les restaurants surpeuplés.  
  - Aléatoire ne fait aucun effort pour éviter les mauvais choix, donc en moyenne, il est moins performant.  

- **Aléatoire vs Fictitious Play** :  
  - Scores : [0, 2, 4, 4, 2, 4, 5, 4]  
  - Fictitious Play prédit les choix des autres joueurs et évite la concurrence.  
  - Aléatoire est complètement imprévisible et ne peut pas tirer parti des erreurs des autres joueurs.  

- **Aléatoire vs Regret Matching** :  
  - Scores : [4, 5, 0, 2, 2, 1, 4, 5]  
  - Regret Matching ajuste ses choix en fonction des performances passées.  
  - Le joueur aléatoire profite du chaos initial pour marquer des points avant que regret matching ne s’ajuste efficacement.  

- **Aléatoire vs Rational Learning** :  
  - Scores : [3, 1, 3, 3, 5, 4, 5, 1]  
  - Rational Learning met à jour ses croyances et prend de meilleures décisions au fil du temps.  
  - Aléatoire ne s’adapte pas et obtient en général de moins bons résultats.  

- **Aléatoire vs Toutes les autres stratégies** :  
  - Scores moyens : [3.24, 2.46, 2.36, 2.68, 2.48, 2.29, 2.37, 2.17]  
  - Aléatoire est en moyenne inférieure à toutes les stratégies adaptatives.  
  - Il peut donner des résultats corrects par hasard, mais il est toujours surpassé sur le long terme.  

---
## Stratégie Têtu

### **Avantages**  
- **Simplicité** : Aucun calcul ni adaptation requis.  
- **Stabilité des choix** : Le joueur sait toujours où il va.  
- **Peut être performant si personne d’autre ne choisit le même restaurant**.  

### **Inconvénients**  
- **Très prévisible** : Facilement contré par des stratégies adaptatives.  
- **Risque de congestion** : Si d'autres joueurs ont un comportement similaire, ils se bloquent mutuellement.  
- **Ne profite pas des opportunités** : Un meilleur choix peut exister, mais Têtu ne le prendra jamais. 

### **Résultats observés** 
- **Têtu vs Aléatoire** `[2, 3, 4, 4, 2, 1, 2, 2]`  
  - Les joueurs aléatoires se répartissent mieux, ce qui leur permet d'éviter des conflits.  

- **Têtu vs Têtu** `[5, 3, 0, 1, 0, 0, 0, 1]`  
  - Certains joueurs ont **0 point**, car ils ont choisi les mêmes restaurants que d'autres et ont été bloqués.  

- **Têtu vs Stochastique** `[4, 3, 1, 2, 3, 2, 2, 1]`  
  - Les joueurs Stochastiques suivent une distribution fixe, mais ils évitent parfois Têtu et prennent d’autres restaurants.  

- **Têtu vs Greedy** `[3, 4, 3, 5, 3, 3, 1, 3]`  
  - Greedy optimise ses choix et peut éviter les restaurants surchargés, ce qui lui donne un léger avantage.  

- **Têtu vs Fictitious Play** `[4, 1, 5, 4, 2, 1, 3, 5]`  
  - Fictitious Play apprend où vont les autres joueurs et essaie de les éviter. Têtu peut en profiter si Fictitious Play l'ignore.  

- **Têtu vs Regret Matching** `[3, 3, 1, 3, 5, 3, 3, 2]`  
  - Regret Matching ajuste ses choix pour maximiser ses gains. Têtu, étant statique, peut être désavantagé si Regret Matching comprend son comportement.  

- **Têtu vs Rational Learning** `[3, 4, 2, 4, 4, 2, 4, 2]`  
  - Rational Learning met à jour ses croyances sur les autres joueurs et peut éviter les choix de Têtu, ce qui donne un avantage aux autres joueurs.  

- **Têtu vs Toutes les autres stratégies** `[3.56, 2.41, 2.41, 2.69, 2.51, 2.2, 2.3, 2.05]`  
  - **Il est efficace si son choix de restaurant est peu contesté**, mais il **échoue lorsqu’il y a trop de concurrence**. 

---

## Stratégie Stochastique  

### **Avantages**  
- **Diversification des choix** : Moins de risque de congestion qu’une stratégie fixe comme Têtu.  
- **Moins prévisible** : Peut surprendre d’autres stratégies adaptatives.  
- **Peut s’adapter légèrement** si la distribution des probabilités favorise certaines options.  

### **Inconvénients**  
- **Pas de véritable adaptation dynamique** : Contrairement à Regret Matching ou Fictitious Play, elle ne réagit pas aux résultats passés.  
- **Peut être sous-performante face à des stratégies qui optimisent mieux leur choix**.  

---

### **Résultats observés**  

- **Stochastique vs Aléatoire** `[4, 2, 4, 3, 3, 1, 2, 2]`  
  - Performances similaires, car les deux stratégies utilisent une part d’aléatoire, mais Stochastique est légèrement plus stable.  

- **Stochastique vs Têtu** `[2, 1, 0, 2, 0, 2, 0, 0]`  
  - Si Têtu bloque des restaurants populaires, Stochastique peut se retrouver en difficulté, car il ne cherche pas activement à éviter la congestion.  

- **Stochastique vs Stochastique** `[3, 1, 0, 0, 2, 4, 2, 0]`  
  - Deux joueurs Stochastiques peuvent se retrouver en concurrence sur certains restaurants, ce qui cause des écarts de scores importants.  

- **Stochastique vs Greedy** `[4, 2, 4, 1, 5, 1, 3, 5]`  
  - Greedy maximise mieux ses choix et peut éviter les mauvais restaurants, ce qui lui donne un avantage sur Stochastique.  

- **Stochastique vs Fictitious Play** `[2, 1, 4, 3, 2, 5, 2, 4]`  
  - Fictitious Play apprend à éviter les mauvais choix, tandis que Stochastique reste figé dans sa distribution, ce qui le désavantage.  

- **Stochastique vs Regret Matching** `[5, 5, 3, 2, 1, 2, 2, 1]`  
  - Regret Matching ajuste ses décisions, ce qui peut lui donner un avantage, mais Stochastique peut parfois avoir de la chance et obtenir de bons scores.  

- **Stochastique vs Rational Learning** `[2, 2, 1, 4, 4, 5, 3, 4]`  
  - Rational Learning essaie d’optimiser ses choix, et Stochastique peut en souffrir s’il tombe trop souvent sur des restaurants déjà choisis.  

- **Stochastique vs Toutes les autres stratégies** `[2.66, 2.39, 2.22, 2.49, 2.59, 2.21, 2.41, 2.36]`  
  - **Performances moyennes** : meilleure que Têtu mais inférieure aux stratégies qui s’adaptent mieux au contexte. 

---
## Stratégie Greedy

###  **Avantages**  
- **Évite les pires choix** : Se dirige vers les restaurants les moins encombrés.  
- **Meilleure répartition des scores** : Ne bloque pas sur une seule option comme Têtu.  
- **Peut surperformer face à des stratégies moins adaptatives** comme Aléatoire ou Stochastique.  

###  **Inconvénients**  
- **Peut se retrouver bloqué** si trop de joueurs adoptent cette stratégie.  
- **Ne prend pas en compte les comportements adverses à long terme** contrairement à Fictitious Play ou Regret Matching.  
- **Dépend fortement de l’état initial** et du niveau de congestion des restaurants.  

### **Résultats observés**  
- **Greedy vs Aléatoire** `[5, 2, 3, 0, 2, 4, 3, 1]`  
  - Greedy maximise mieux ses choix, mais Aléatoire peut parfois éviter la congestion par pure chance.  

- **Greedy vs Têtu** `[4, 0, 2, 1, 0, 2, 0, 0]`  
  - Greedy domine largement, car Têtu se bloque souvent sur un mauvais choix.  

- **Greedy vs Stochastique** `[4, 2, 2, 3, 2, 2, 1, 0]`  
  - Stochastique reste compétitif mais ne cherche pas activement à éviter les mauvais choix comme Greedy.  

- **Greedy vs Greedy** `[3, 5, 2, 4, 4, 2, 2, 3]`  
  - Si trop de joueurs jouent Greedy, cela peut créer une compétition interne et diminuer les scores moyens.  

- **Greedy vs Fictitious Play** `[3, 2, 2, 5, 3, 2, 3, 3]`  
  - Fictitious Play s’adapte mieux aux tendances du jeu, ce qui peut donner un léger avantage sur Greedy.  

- **Greedy vs Regret Matching** `[2, 4, 2, 2, 2, 2, 3, 3]`  
  - Regret Matching ajuste ses décisions, ce qui peut contrer Greedy sur le long terme.  

- **Greedy vs Rational Learning** `[3, 1, 4, 4, 3, 4, 3, 3]`  
  - Rational Learning, qui optimise en fonction des choix adverses, peut obtenir de bons résultats contre Greedy.  

- **Greedy vs Toutes les autres stratégies** `[3.18, 2.45, 2.16, 2.59, 2.47, 2.4, 2.31, 2.14]`  
  - **Performances correctes** mais limitées face à des stratégies qui anticipent mieux les choix des autres.  

---

## Stratégie Fictitious Play

###  **Avantages**
- **Apprend et s'adapte aux choix adverses** : Analyse les décisions passées pour prédire les prochaines.  
- **Meilleure gestion de la concurrence** : Peut éviter les restaurants surchargés à long terme.  
- **Plus stable que Greedy ou Aléatoire** : Exploite les tendances des autres joueurs.  

###  **Inconvénients** 
- **Vulnérable aux stratégies imprévisibles** comme Aléatoire.  

### **Résultats observés**  
- **Fictitious Play vs Aléatoire** `[2, 4, 3, 1, 4, 1, 3, 3]`  
  - Aléatoire ne suit pas de schéma, ce qui rend la prédiction difficile pour Fictitious Play.  

- **Fictitious Play vs Têtu** `[5, 1, 0, 0, 0, 0, 2, 2]`  
  - Fictitious Play domine, car il comprend vite que Têtu ne change jamais de choix et en profite.  

- **Fictitious Play vs Stochastique** `[4, 3, 3, 1, 2, 0, 1, 1]`  
  - Stochastique suit une distribution fixe, donc Fictitious Play peut exploiter ses tendances.  

- **Fictitious Play vs Greedy** `[3, 3, 4, 4, 4, 5, 1, 1]`  
  - Greedy prend des décisions opportunistes à court terme, ce qui peut parfois déjouer Fictitious Play.  

- **Fictitious Play vs Fictitious Play** `[4, 1, 3, 4, 3, 3, 1, 4]`  
  - Deux joueurs Fictitious Play s’observent mutuellement, ce qui peut créer des comportements cycliques.  

- **Fictitious Play vs Regret Matching** `[2, 4, 0, 1, 4, 2, 3, 3]`  
  - Regret Matching s’adapte dynamiquement, ce qui peut le rendre plus efficace contre Fictitious Play.  

- **Fictitious Play vs Rational Learning** `[3, 2, 3, 4, 5, 3, 2, 3]`  
  - Rational Learning ajuste ses croyances sur les décisions adverses, ce qui peut le rendre plus efficace que Fictitious Play.  

- **Fictitious Play vs Toutes les autres stratégies** `[3.31, 2.46, 2.47, 2.61, 2.68, 2.26, 2.21, 2.12]`  
  - **Performances solides**, mais légèrement en dessous des stratégies qui s’adaptent plus dynamiquement comme Regret Matching ou Rational Learning.  

---

## Stratégie Regret Matching

###  **Avantages**
- **S'adapte dynamiquement aux erreurs passées** : Modifie ses choix en fonction des regrets accumulés.  
- **Bonne capacité d'optimisation** : Peut converger vers des stratégies efficaces sur le long terme.  

###  **Inconvénients** 
- **Vulnérable aux stratégies aléatoires** : Ne peut pas toujours prédire des décisions imprévisibles.  
- **Apprentissage progressif** : Nécessite plusieurs itérations avant d'être réellement efficace.  
- **Moins réactif que Rational Learning** : N’intègre pas de modèle des autres joueurs, seulement ses propres regrets.  

### **Résultats observés** 
- **Regret Matching vs Aléatoire** `[2, 2, 3, 3, 2, 3, 3, 4]`  
  - Performance moyenne, car Aléatoire empêche Regret Matching d'exploiter des tendances fixes.  

- **Regret Matching vs Têtu** `[5, 0, 1, 2, 0, 1, 0, 1]`  
  - Têtu étant prévisible, Regret Matching l'exploite efficacement et obtient un bon score.  

- **Regret Matching vs Stochastique** `[3, 1, 1, 1, 3, 2, 2, 2]`  
  - Stochastique suit une distribution probabiliste, ce qui réduit l'efficacité de l'ajustement basé sur les regrets.  

- **Regret Matching vs Greedy** `[4, 4, 3, 3, 4, 3, 1, 3]`  
  - Greedy prend des décisions opportunistes, ce qui peut perturber la convergence de Regret Matching.  

- **Regret Matching vs Fictitious Play** `[3, 4, 3, 0, 2, 4, 4, 4]`  
  - Fictitious Play cherche à prédire les choix adverses, ce qui peut lui donner un avantage sur Regret Matching.  

- **Regret Matching vs Regret Matching** `[2, 3, 4, 4, 4, 4, 2, 1]`  
  - Deux joueurs en Regret Matching peuvent converger vers une solution stable, mais avec des résultats variables selon les choix initiaux.  

- **Regret Matching vs Rational Learning** `[3, 2, 4, 4, 5, 4, 1, 2]`  
  - Rational Learning ajuste ses croyances et peut surpasser Regret Matching en s’adaptant plus intelligemment.  

- **Regret Matching vs Toutes les autres stratégies** `[3.19, 2.29, 2.48, 2.65, 2.54, 2.36, 2.2, 2.26]`  
  - **Bonne performance globale**, légèrement inférieure à Rational Learning mais plus efficace que les stratégies fixes.  

---

## Stratégie Rational Learning

###  **Avantages**
- **Capacité d'adaptation élevée** : Met à jour ses croyances sur les autres joueurs pour optimiser ses décisions.  
- **Efficace contre les stratégies non adaptatives**   

###  **Inconvénients** 
- **Sensibilité aux stratégies imprévisibles** : Moins performant contre Aléatoire ou Stochastique.  
- **Peut être piégé par d'autres joueurs apprenants** : Face à Regret Matching ou Fictitious Play, la performance est moins stable.  


### **Résultats observés** 
- **Rational Learning vs Aléatoire** `[3, 2, 4, 2, 1, 0, 3, 4]`  
  - **Résultat contrasté**, car Aléatoire ne permet pas d’exploiter de régularités dans les choix adverses.  

- **Rational Learning vs Têtu** `[4, 1, 1, 0, 2, 0, 0, 1]`  
  - **Large avantage**, Têtu étant prévisible, Rational Learning peut l'exploiter efficacement.  

- **Rational Learning vs Stochastique** `[2, 3, 0, 0, 1, 2, 2, 2]`  
  - **Difficulté à s’adapter**, car Stochastique introduit une distribution de choix qui brouille les apprentissages.  

- **Rational Learning vs Greedy** `[2, 5, 5, 5, 2, 3, 1, 2]`  
  - **Performance inégale**, Greedy étant opportuniste, il peut perturber l'apprentissage de Rational Learning.  

- **Rational Learning vs Fictitious Play** `[2, 4, 3, 2, 5, 0, 3, 4]`  
  - **Résultats variés**, car Fictitious Play et Rational Learning apprennent tous les deux, mais de manières différentes.  

- **Rational Learning vs Regret Matching** `[2, 5, 0, 2, 3, 1, 1, 4]`  
  - **Concurrence forte**, Regret Matching optimise ses choix différemment et peut parfois mieux performer.  

- **Rational Learning vs Rational Learning** `[4, 5, 3, 4, 4, 2, 1, 2]`  
  - **Convergence possible**, mais résultats dépendants des conditions initiales.  

- **Rational Learning vs Toutes les autres stratégies** `[3.06, 2.44, 2.22, 2.47, 2.69, 2.32, 2.18, 2.38]`  
  - **Performance globalement bonne**, mais légèrement inférieure à Fictitious Play et Greedy sur certaines simulations.  






## Conclusion
Nous avons implémenté 7 stratégies différentes pour le jeu du restaurant. Les résultats obtenus montrent que la stratégie têtu est la meilleure. Cela peut s'expliquer par le fait qu'étant donné qu'elle choisit toujours le même restaurant, les stratégies d'apprentissage le savent et donc évitent ce restaurant, lui laissant ainsi le champ libre pour être nourrie.