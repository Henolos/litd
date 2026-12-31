# CTRL-SIM-01 — préqualification indépendante du moteur

31 décembre 2026. CTRL-01 à CTRL-10 inchangées. Sources : https://worldofwarcraft.blizzard.com/en-us/news/24244455 ; https://www.guildwars2.com/en/news/meet-the-wyvern-in-guild-wars-2-heart-of-thorns/ .

Critères : reprise bornée, alternance sans contournement, symétrie, préservation des dégâts, anatomie et immunités, lisibilité, intérêt tactique. Premier modèle : 8 tours, 3 événements (aucun, contrôle A, contrôle B), 6561 séquences, 10 graines 0–9 par séquence, 65610 essais par variante. Compteur commun de tours consécutifs neutralisés, remis à zéro après tour libre. A : probabilité max(0.1,1-0.3*compteur), B : contrôle d'un tour réduit de moitié avec arrondi inférieur après premier tour bloqué, C : protection après deux tours bloqués. Paramètres expérimentaux non normatifs.

Résultats Python exécutés : A 52.82% tours bloqués, maximum 4, 18560 essais dépassant 2 ; B 41.92%, maximum 1, 0 ; C 54.96%, maximum 2, 0. Aucun choix définitif. A ne garantit pas une borne avec probabilité résiduelle positive. B/C bornées dans ce modèle seulement. Les deux types de contrôle sont abstraits et identiques fonctionnellement. Anatomie, dégâts, immunités, durée multiple, contrôles partiels et sauvegarde non modélisés. Pas de validation indépendante ni Unity.

Reproduction Python 3 :
```python
import random,itertools
for mode in 'ABC':
    worst=total=cases=failures=0
    for seq in itertools.product(range(3),repeat=8):
        for seed in range(10):
            rng=random.Random(seed); streak=mx=lost=0
            for effect in seq:
                if effect==0: blocked=False
                elif mode=='A': blocked=rng.random()<max(.1,1-.3*streak)
                elif mode=='B': blocked=streak<1
                else: blocked=streak<2
                streak=streak+1 if blocked else 0
                mx=max(mx,streak); lost+=blocked
            worst=max(worst,mx); total+=lost; cases+=1; failures+=mx>2
    print(mode,cases,worst,round(total/cases/8*100,2),failures)
```

Recherche Internet avant prochains choix importants. Étape suivante : modèle multi-tour et fonctions affectées, puis invariants anatomiques et immunités. Aucun changement de règle.
