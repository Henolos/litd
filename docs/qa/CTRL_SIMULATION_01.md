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

## Extension multi-tour — 31 décembre 2026
559872 séquences évaluées (6^6 x 6 configurations x 2 anatomies), plus 7776 assertions immunité/anatomie totale. Événements : aucun, contrôle complet 1/2/3 tours, fonction 1 pour 1 tour, fonction 2 pour 3 tours. Timers max, décrément par tour. A graine fixe 0 par séquence, probabilité résiduelle 10%. B durée divisée par 2^streak arrondie vers le bas PLUS libération fonctionnelle au seuil k (hybride). C libération au seuil k sans réduction de durée. Libération suspend les restrictions artificielles un tour sans effacer les timers. Résultats intact/blessé (% tours perdus), maximum consécutif : A 58.54/68.66,5 ; B1 39.02/44.97,1 ; B2 50.20/58.49,2 ; C1 41.46/46.39,1 ; C2 54.76/61.56,2 ; C3 61.62/71.22,3. Les assertions vérifient seulement l'absence de tours perdus attribués au contrôle artificiel en immunité ou incapacité totale ; pas une preuve de restauration anatomique, dégâts, actions réelles ou symétrie runtime. Aucune sélection définitive. Sources vérifiées : https://worldofwarcraft.blizzard.com/en-us/news/24244455 ; https://wiki.guildwars2.com/wiki/Defiance_bar . Prochain test : B pur contre hybride, états fonctionnels explicites, dommages et sauvegarde. Recherche Internet avant prochain choix important.

## CTRL-SIM-03 — comparaison coefficients
839808 essais réellement exécutés : 6^6 séquences x 9 configurations x 2 anatomies. Coefficient résiduel 25/50/75%, seuil 0 (pur), 1 ou 2 (hybride). Résultats intact/blessé/max : pur25 52.29/62.98/3 ; pur50 54.06/64.87/3 ; pur75 57.10/68.21/4 ; hybride1-25 et 50 39.02/44.97/1 ; hybride1-75 40.35/45.91/1 ; hybride2-25 48.23/56.60/2 ; hybride2-50 50.20/58.49/2 ; hybride2-75 50.37/58.49/2. Aucun dépassement du seuil hybride. Modèle abstrait, non représentatif statistiquement des combats LITD. Pas de sélection définitive ni preuve runtime. Script local ctrl_compare.py. Prochaine étape : scénarios canoniques, dégâts, sauvegarde et validation indépendante. Recherche Internet avant prochain choix important.

## CTRL-SIM-04 — invariants fonctionnels
Exécution Python : 93312 séquences, 466560 transitions, assertions réussies. Trois fonctions abstraites (mobilité, parole, action manuelle), six événements, cinq tours, quatre masques anatomiques et trois masques d'immunité. Hybride 50%, seuil 2. Vérifications : aucune fonction anatomiquement perdue restaurée, aucun timer sur fonction immunisée, dégâts numériques inchangés, compteur borné à deux, reprise JSON avant chaque transition identique. Les masques ne sont pas des compétences canoniques ; dégâts arbitraires, immunités fonctionnelles simplifiées, pas de simulation multi-acteurs, ni sauvegarde disque, ni validation indépendante. Aucun choix définitif. Recherche Internet avant prochain choix important.

## CTRL-SIM-05 — multi-sources
Exécution Python vérifiée : 187500 séquences (25 couples d'événements sur 3 tours, 4 anatomies, 3 immunités), 562500 transitions. Toutes assertions réussies : borne 2, anatomie, immunité, dégâts, reprise JSON, permutation des deux sources dans le modèle simultané. Hybride 50%, seuil 2. Modèle à cible unique, pas de combat complet, pas de preuve de causalité générale ni de validation indépendante. Candidat recommandé, adoption non acquise. Recherche Internet avant prochain choix important.

## CTRL — réorientation ludique (31 décembre 2026)
Retour utilisateur : une faible fréquence de tours jouables peut être frustrante. Le candidat hybride 50%/seuil 2 n'est pas adopté. Préserver les preuves précédentes. Comparer restrictions fonctionnelles partielles et neutralisation totale exceptionnelle ; candidat expérimental : au plus un tour artificiellement perdu suivi de deux occasions d'action, hors incapacité anatomique réelle. Ne pas inventer d'action incompatible. Mesurer tours avec action significative, diversité des choix, contre-jeu, durée des combats ; plaisir et frustration nécessitent essais humains. Aucun seuil définitif ni modification normative. Recherche Internet avant prochain choix important.

## CTRL-SIM-06 — disponibilité des actions
Python exécuté : 3 profils abstraits x 8^5 séquences x 5 tours x 3 variantes = 1474560 tours. Comptages perdu/unique/multiple/complet : ancien 60912/20480/266240/143888 ; nouveau 52107/20480/266240/152693 ; référence optimiste 0/20480/266240/204800. Protection modélisée par suspension intégrale des restrictions artificielles, borne optimiste et non comportement cible partiel. Profils et masques non canoniques, aucune pondération réaliste, aucune mesure de pertinence ou plaisir. Prochaine étape : actions canoniques et utilité contextuelle, protection minimale. Aucun choix normatif. Recherche Internet avant prochain choix important.

## CTRL-SIM-07 — cadrage de la protection minimale
Document maître consulté : un PA par unité et tour, quatre compétences sélectionnables, accessibilité selon portée/rangs/obstacles/états, interception conditionnelle, REC-02 sans second essai passif automatique. Candidat non normatif : rechercher le sous-ensemble minimal de restrictions artificielles à suspendre pour rendre une action utile disponible pendant la protection, sans modifier anatomie, portée, ressources ou compétences équipées. Comparer à suspension intégrale et absence de protection ; mesurer actions utiles, restrictions conservées et tours perdus. Catalogue complet des préconditions et utilités non vérifié ; aucune simulation nouvelle revendiquée. Recherche Internet avant choix définitif, validation humaine requise.
