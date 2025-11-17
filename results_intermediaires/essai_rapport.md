## 1. Stratégie Greedy : rigide et inefficace

- **Résultats faibles** : Greedy est la pire stratégie en termes de performance moyenne (**1.5 points**).
- **Pourquoi ?** Greedy suit une règle fixe sans s’adapter, ce qui le rend **facilement exploitable** par les autres joueurs.
- **Exemple marquant** : Contre Regret Matching et Rational Learning, il obtient **seulement 1 point** en moyenne.
- **Conclusion** : **Greedy n’est pas une bonne stratégie quand les autres joueurs sont adaptatifs.**

**Quand utiliser Greedy ?** : seulement si tous les autres joueurs sont aussi Greedy.

---

## 2. Fictitious Play : adaptative mais parfois incohérente

- **Résultats moyens** : Avec **2.25 points** en moyenne, cette stratégie est plus efficace que Greedy.
- **Pourquoi ?** Fictitious Play ajuste ses choix en fonction des tendances adverses, mais il met du temps à converger vers une bonne solution.
- **Faiblesses** : Contre lui-même, il a **un score très bas (1 point)**, ce qui signifie qu’il crée une sorte d’auto-blocage.
- **Points forts** : Contre **Greedy et Rational Learning**, il obtient **3 points**.
- **Conclusion** : **Fictitious Play est une stratégie adaptative correcte, mais instable et inefficace contre lui-même.**

**Quand utiliser Fictitious Play ?** : contre des stratégies rigides comme Greedy.

---

## 3. Regret Matching : une stratégie qui fonctionne bien contre les choix fixes

- **Résultats bons** : Avec **2.5 points** en moyenne, Regret Matching est l’une des meilleures stratégies testées.
- **Pourquoi ?** Il ajuste les probabilités de ses choix en fonction des regrets passés, ce qui lui permet d'exploiter les stratégies rigides.
- **Points forts** : Il **domine Greedy (4 points)** et obtient de bons scores contre lui-même (**3 points**).
- **Faiblesses** : Il est inefficace contre Rational Learning (**1 point**).
- **Conclusion** : **Regret Matching est efficace contre les stratégies fixes, mais il souffre contre des joueurs plus sophistiqués comme Rational Learning.**

**Quand utiliser Regret Matching ?** : contre des adversaires non adaptatifs (ex. Greedy).

---

## 4. Rational Learning : la stratégie la plus polyvalente

- **Résultats stables** : Avec **2.5 points** en moyenne, Rational Learning est aussi efficace que Regret Matching, mais plus équilibré.
- **Pourquoi ?** Rational Learning apprend de ses erreurs tout en restant plus stable que Regret Matching.
- **Points forts** : Il **bat Fictitious Play (4 points)** et obtient de bons scores contre Greedy (**3 points**).
- **Faiblesses** : Il **se débrouille mal contre lui-même (1 point)**, ce qui indique qu’il a du mal à stabiliser son propre apprentissage quand tout le monde l’utilise.
- **Conclusion** : **Rational Learning est une des stratégies les plus robustes, capable de s’adapter et d’obtenir des scores compétitifs contre la plupart des autres approches.**

**Quand utiliser Rational Learning ?** : quand il y a un mélange de stratégies, car il s’adapte bien sans être trop vulnérable.

