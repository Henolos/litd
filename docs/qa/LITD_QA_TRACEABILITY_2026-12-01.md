# Matrice de traçabilité QA — 2026-12-01

Revue documentaire de 55 références modifiées entre #643 et #652, hors COM-15 traité séparément. Source consultée : document maître blob fb0e7f00e07c197593ccffc3f81ab3514aedea5e. Correspondances de périmètre, pas certification exhaustive des décisions ultérieures. Aucun statut de source ni de test promu. Les critères incomplets restent ouverts.

| ID | Localisateur existant | Observation |
|---|---|---|
| COM-14 | 4, 29 | V8.1 §4 et V8.2 §29 : mort définitive et crédits posthumes ; compléter par règles de mort hors anéantissement. |
| COM-16 | 14–29 | V8.2 §14–29 : maîtrise et contributions ; paramètres indicatifs non équilibrés. |
| EXP-01 | 1 (topologie à nœuds uniquement) | V8.1 §1 : topologie seulement ; schéma JSON et validité procédurale nécessitent preuves distinctes. |
| EXP-05 | 1 (chemins cachés uniquement) | V8.1 §1 : chemins cachés autorisés ; modalités de détection non couvertes. |
| EXP-12 | 4, 8 | V8.1 §4/8 : persistance après succession ; non-rejeu des événements et sélection des nœuds non démontrés par ces seuls articles. |
| EXP-14 | 4, 9, 10 | V8.1 §4/9/10 : continuité et indépendance des quêtes, exceptions héros uniques. |
| SAV-01 | 30–37 | V8.3 / V8.2 : Intégrité et architecture §30–37 |
| SAV-02 | 1. Unité atomique | V8.3 / V8.2 : Unité atomique |
| SAV-03 | 3. Validation | V8.3 / V8.2 : Validation durable |
| SAV-04 | 4. Reconstruction | V8.3 / V8.2 : Reconstruction ordonnée |
| SAV-05 | 4. Reconstruction; 5. Invariants | V8.3 / V8.2 : Unicité et invariants |
| SAV-06 | 5. Invariants | V8.3 / V8.2 : Non résurrection |
| SAV-07 | 5. Invariants | V8.3 / V8.2 : Identité unique |
| SAV-08 | 1. Unité atomique; 5. Invariants | V8.3 / V8.2 : Succession unique |
| SAV-09 | 5. Invariants | V8.3 / V8.2 : Ressources non dupliquées |
| SAV-10 | 5. Invariants | V8.3 / V8.2 : Équipements non dupliqués |
| SAV-11 | 5. Invariants | V8.3 / V8.2 : Quêtes persistantes |
| SAV-12 | 5. Invariants (durée et causalité des effets uniquement) | V8.3 / V8.2 : Durée et causalité des effets ; blessures à compléter |
| SAV-13 | 2. Journal durable | V8.3 / V8.2 : État aléatoire journalisé |
| SAV-14 | 37 | V8.3 / V8.2 : SHA-256 canonique |
| SAV-15 | 37, 39 (détection divergence et refus de restauration) | V8.3 / V8.2 : Divergence et refus |
| SAV-16 | 38 | V8.3 / V8.2 : Migrations versionnées |
| SAV-17 | 38 | V8.3 / V8.2 : Originaux préservés |
| SAV-18 | 39 | V8.3 / V8.2 : Récupération guidée |
| SAV-19 | 40 | V8.3 / V8.2 : Essais Windows §40 ; fermeture forcée détaillée à compléter |
| SAV-20 | 4. Reconstruction; 5. Invariants | V8.3 / V8.2 : Ordre strict |
| PRO-01 | 7 (niveau hérité uniquement) | V8.1 §7 : niveau hérité seulement. |
| PRO-02 | 11, 12 | V8.2 §11/12 : points liés au niveau et contraintes de classe. |
| PRO-03 | 11, 14 | V8.2 §11/14 : passifs personnels à regagner. |
| PRO-04 | 15–17 | V8.2 §15–17 : jalon fondamental, diversité et contribution. |
| PRO-05 | 15–17 | V8.2 §15–17 : jalon avancé et danger significatif. |
| PRO-06 | 17, 21, 25 | V8.2 §17/21/25 : diversité et menaces distinctes. |
| PRO-07 | 22, 27 | V8.2 §22/27 : contribution causale significative. |
| PRO-08 | 27, 28 | V8.2 §27/28 : causalité différée sans limite arbitraire. |
| PRO-09 | 24–26 | V8.2 §24–26 : anti-farming ; seuils indicatifs. |
| PRO-10 | 7, 11–13 | V8.1 §7 et V8.2 §11–13 : niveau hérité, identité distincte. |
| PRO-11 | 4, 5, 8 | V8.1 §4/5/8 : acquis collectifs, archives et relations. |
| PRO-12 | 7, 11, 13, 29 | V8.1 §7 et V8.2 §11/13/29 : acquis personnels non hérités. |
| PRO-13 | 5. Invariants | V8.3 invariants : aucun crédit personnel posthume. |
| PRO-14 | 5. Invariants | V8.3 invariants et V8.2 §27 : unicité des crédits. |
| REF-04 | 15, 18 | V8.2 §15/18 : entraînement complémentaire. |
| REF-05 | 18 | V8.2 §18 : bonus plafonnés, valeurs non fixées. |
| REF-10 | V8.1 Règles actives après Game Over, point 6 | V8.1 règles après Game Over §6 : persistance seulement ; remboursement intégral et amélioration unitaire non justifiés ici. |
| PSY-05 | 8 (persistance des relations uniquement) | V8.1 §8 : persistance relationnelle seulement. |
| INT-05 | 8, 29 (relations et mémoire uniquement) | V8.1 §8 et V8.2 §29 : mémoire et mort ; détail des réactions non couvert. |
| INT-06 | 4, 34 | V8.1 §4 et V8.2 §34 : succession et journal durable. |
| INT-07 | 15–24 | V8.2 §15–24 : maîtrise par situations résolues. |
| INT-08 | 27, 28 | V8.2 §27/28 : effets différés et causalité. |
| INT-09 | 29 | V8.2 §29 : effet persistant possible, aucun crédit posthume. |
| INT-10 | 20 | V8.2 §20 : capture réussie, contribution et survie. |
| INT-11 | 19 | V8.2 §19 : acquis conservés si survivant ; RET encadre retraite. |
| INT-16 | 15, 18, 24 | V8.2 §15/18/24 : entraînement complémentaire et anti-farming. |
| INT-18 | 1. Unité atomique | V8.3 unité atomique : conséquences interdépendantes ; frontières de réaction à préciser. |
| INT-19 | 4. Reconstruction | V8.3 reconstruction : réapplication ordonnée sans resimulation. |
| INT-20 | 4; V8.1 Règles actives après Game Over, point 6 | V8.1 §4 et règles après Game Over §6 : monde et biens du hub ; compléter par conséquences de défaite et règles de possession. |

Priorités : compléter SAV-19, REF-10, INT-20, EXP-01/12 et SAV-12 ; vérifier les sources des critères partiels et la préséance des PR non fusionnées. COM-15 : voir preuve ARCH-05 du 1 décembre. Aucun changement moteur.

## Complément du 2 décembre 2026

- SAV-19 : V8.3 phase P5 exige explicitement fermeture forcée, reprise et disque réel Windows. Critères détaillés et preuve physique restent ouverts.
- SAV-12 : règle 16 de persistance des blessures et amputations, FIN-18 et CAP-B06/D14/G17 complètent les invariants V8.3. Tests non exécutés.
- EXP-01 : décision validée de génération sous contraintes et validation indépendante, dix contrôles obligatoires. Le schéma seul ne suffit pas.
- EXP-12 : SIM-11 interdit le recalcul des événements résolus ; sélection des nœuds conditionnée par accessibilité réelle (RET-NAV). Ne pas généraliser le prototype à toutes les cartes.
- REF-10 : source économique historique à distinguer d'une décision canonique ; remboursement et progression unitaire restent à confirmer par décision originale.
- INT-20 : V8.1 règles actives après Game Over §2/6/7 : persistance du monde, quêtes, biens déposés et relations ; équipement porté non transféré automatiquement. Règle EC03 à réconcilier avec #667 non fusionnée.

Inventaire provisoire seulement : aucune promotion des 129 statuts NOT_RUN, aucune certification runtime. Les réserves ci-dessus ne sont pas déclarées résolues par la fusion documentaire.
