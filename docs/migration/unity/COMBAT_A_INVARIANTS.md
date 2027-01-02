# Combat A — transfert des invariants vers Unity

Source historique #672 b54df9079ce6f9030e49568b2f2fa40f81287835, archives de #703 : tests/godot/test_combat_a_headless.gd.txt et scripts/prototype/combat_a.gd.txt. Matrice BOU_J_RULE_TRACEABILITY_2026-12-02.md sur main. Lecture statique uniquement ; aucune exécution nouvelle.

| ID | Assertion historique | Référence BOU indicative | Recette cible / limite |
|---|---|---|---|
| CA01 | Quatre membres et ordre fixture | E02, D07 | Distinguer prologue et choix libre ; ordre non normatif |
| CA02 | Attaque sans cible refusée | D03, H24 | Refuser action monocible sans cible admissible |
| CA03 | Index inexistant et cible vaincue refusés | D03, H24 | Tester admissibilité selon compétence et règles réelles |
| CA04 | Sélection valide et attaque affectant uniquement la cible | D03 | Cas monocible seulement ; ne pas interdire zones ou rebonds |
| CA05 | Action consommée et rotation des acteurs | D07 | Tester initiative et PA réels, pas un ordre fixe |
| CA06 | Garde persistante jusqu'à attaque, puis consommée | D11 | Fixture historique ; appliquer règles de défense validées, pas durée imposée |
| CA07 | Ennemi restant agit avant nouveau round | D07 | Tester ordonnanceur selon INIT, pas séquence imposée |
| CA08 | Victoire bloque attaque et garde | D24 | Tester phase terminale selon FIN, sans confondre mission et combat F02 |
| CA09 | Redémarrage indépendant | D05, D29, I06 | Réinitialisation de fixture uniquement ; état réel conservé en campagne |

## Lacunes observées
Défaite, acteurs incapables, bornes PV, roster invalide et journal : comportements présents dans code mais couverture dédiée non établie par le test relu. Garde globale testée avec chiffres expérimentaux. Pas de preuve de PA, initiative réelle, anatomie, afflictions, réactions, interruption, sauvegarde RNG, continuité carte, UX humaine. D05/D29/D30, G37, H23/H24/H26 et I19/I20 restent à qualifier. Le clic en deux étapes de la maquette ne démontre pas H26. Les 266 règles restent inchangées ; aucune promotion des niveaux P/D. Les références ci-dessus sont des rapprochements documentaires, non des validations normatives.

## Réutilisation
Préparer les cas de test C# indépendants du moteur lorsque possible, puis tests d'intégration Unity sur le système unique retenu. Aucun choix de framework ni code runtime ici. Critère de clôture de ce lot documentaire : chaque assertion historique rapprochée d'un cas cible ou explicitement classée fixture ; qualification Unity NOT_RUN. Recherche Internet avant prochain choix important.
