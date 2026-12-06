# ANA-03 : Locomotion comparée pour LITD

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire rédigée ; transfert `experimental`, non testé. **Pertinence :** rigs et animation 2D du bestiaire, profils gauche et droit. **Confiance :** élevée pour les comparaisons du corpus dans leur milieu, moyenne pour le transfert vers les sprites.

## Arbitrage transversal

La posture du pied décrit la partie distale en contact, pas le nombre de membres, la cadence ni la capacité de déplacement. Une séquence quadrupède peut changer à structure constante ; une allure bipède rapide n’est pas nécessairement aérienne. Les déplacements par appuis, par onde et par déformation d’une surface porteuse demandent des repères graphiques distincts. La terre, l’eau et l’air ne sont pas interchangeables, et une lecture visuelle de déplacement ne valide pas cette capacité en jeu.

| Question | Variantes à comparer | Condition de transfert |
| --- | --- | --- |
| Quel contact est porteur ? | Appui plantaire, digital ou distal de sabot ; marche bipède ou quadrupède | Garder le pied chargé stable au sol dans le référentiel d’écran ; comparer les allures à vitesse égale. |
| Qu’est-ce qui entretient la progression ? | Contacts discrets, progression basse, onde axiale et propulsion en eau | Préserver cohérence entre contacts, amplitude et progression ; pas de récupération brute d’une capture. |
| Comment lire une transition ? | Changement d’appuis au mur, plongée, battu–plané, envol et réception | Marquer l’événement avec les poses et leur chronologie ; préserver les accès et capacités canoniques. |
| Que mutualiser pour le rig ? | Séquence de poses, zones d’ancrage, réglages d’amplitude, ou familles séparées | Ne partager un cycle que si la lecture du poids, du support et de l’orientation survit à la caméra cible. |

## Épreuve de synthèse proposée, non exécutée

Préparer un témoin immobile et trois cycles originaux courts à distance constante. Montrer d’abord contact, phase libre et transfert sans effets visuels, puis avec l’habillage déjà prévu. Noter glissements, fausses prises et incohérences gauche/droite. Garder les corrections qui séparent l’allure et la silhouette sans changer collisions, afflictions, IA, accès ou nombre d’animaux jouables. Le coût de production n’a pas été mesuré.

## Études de détail (12/12)

- [ANA-03-01 · Plantigrade](ETUDE_APPUI_PLANTIGRADE.md)
- [ANA-03-02 · digitigrade](ETUDE_APPUI_DIGITIGRADE.md)
- [ANA-03-03 · onguligrade](ETUDE_APPUI_ONGULIGRADE.md)
- [ANA-03-04 · bipède](ETUDE_LOCOMOTION_BIPEDE.md)
- [ANA-03-05 · quadrupède](ETUDE_LOCOMOTION_QUADRUPEDE.md)
- [ANA-03-06 · rampant](ETUDE_LOCOMOTION_RAMPANTE.md)
- [ANA-03-07 · ondulatoire](ETUDE_LOCOMOTION_ONDULATOIRE.md)
- [ANA-03-08 · nage](ETUDE_LOCOMOTION_NAGE.md)
- [ANA-03-09 · vol battu/plané](ETUDE_LOCOMOTION_VOL_BATTU_PLANE.md)
- [ANA-03-10 · fouissage](ETUDE_LOCOMOTION_FOUISSAGE.md)
- [ANA-03-11 · grimpe](ETUDE_LOCOMOTION_GRIMPE.md)
- [ANA-03-12 · saut](ETUDE_LOCOMOTION_SAUT.md)

## Corpus, droits et revalidation

- [Expérience sur l’effet de la posture du pied en marche humaine](https://pubmed.ncbi.nlm.nih.gov/20154195/)
- [Comparaison des phasages de pas à basse vitesse chez les quadrupèdes](https://pmc.ncbi.nlm.nih.gov/articles/PMC5599235/)
- [Mesures de frottement et d’ondulation chez le serpent](https://pmc.ncbi.nlm.nih.gov/articles/PMC2700932/)
- [Étude en soufflerie, vol battu et plané du martinet](https://pmc.ncbi.nlm.nih.gov/articles/PMC3938594/)
- [Étude des mouvements des membres des taupes sur deux types de substrat](https://pubmed.ncbi.nlm.nih.gov/30718373/)
- [Mesure des forces et de la pose à l’atterrissage chez le gecko à crête](https://pmc.ncbi.nlm.nih.gov/articles/PMC8630229/)

Références `REFERENCE_ONLY`, sans actif externe repris. Rouvrir sur preuve contradictoire ou changement de portée, référence, vitesse d’affichage ou support canonique. [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
