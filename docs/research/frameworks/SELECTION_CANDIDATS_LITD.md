# Sélection conditionnelle des frameworks LITD
2026-12-04. Synthèse des lots FRW et 01–06, pas adoption. Exigences issues des acquis connus, pas réconciliation exhaustive du document maître. Sources reconsultées https://orkframework.com/features/ et https://elliottfhotmailfr.itch.io/rpg-template-25d-godot ; devlog https://elliottfhotmailfr.itch.io/rpg-template-25d-godot/devlog/1767820/a-new-area-the-old-mine-rpg-template-25d-14 confirme 1.4 et 39 tests annoncés au 10 novembre, pas dernière version garantie. Pro temps réel hors besoin.
## Indispensables : fonctions, non produits
Combat tour par tour, formation, afflictions et immunités validées, inventaire commun et équipement, progression, exploration à noeuds, génération propre, sauvegarde SQLite, interface et art modulaire. Préserver règles, données, tests, ART-2D, générateurs et DEV03 ; pas de réouverture sans régression.
## Liste resserrée
- Socle Godot conditionnel : Hollowbrook et ses sept kits intégrés, qualification Work distincte. Battle/Inventory/Skill Tree/Quest Log/Crafting/Shop : vérifier versions et conformité ; Achievements différable.
- Alternative moteur : Unity + ORK4, conserver comme comparateur, pas achat ni migration. Documentation officielle confirme classes, factions, IA et schematics intégrés.
- Compléments si lacune démontrée : Dialogue Manager OU Dialogic, Inventory Forge outil auteur séparé, ModularChar extraction ciblée, LimboAI OU Beehave si IA existante insuffisante.
- Réserves : GAS stratégie de calcul, GLoot alternative inventaire, QuestSystem alternative quêtes, Inventory Complete modules économiques, Skelerealms étude factions. Pas de cumul de propriétaires.
- Écarter intégration intacte ARPG calculateur (réactions interdites, collision DamageCalculator avec GAS), Taos comme socle (couplage), Hollowbrook Pro temps réel, éditeurs payants redondants. Références conservées.
## Porte de décision
Retour Work : archive/hash/version/licences, import, tests annoncés réellement exécutés, boucle guilde→carte→combat→récompense→retour, conformité afflictions/formation, adaptation SQLite et ART-2D, effort mesuré. Comparer ORK sur mêmes exigences, coûts et temps, distinguer estimation et mesure. Aucun nouveau laboratoire. Ne pas attendre la qualification de tous les candidats secondaires. Recherche documentaire : indexer les lots, marquer limites, clôturer sélection provisoire ; qualification technique distincte. Avant choix rechercher Internet. Aucun achat, fusion, migration ou changement de règles.

## Consolidation des risques résiduels — 2026-12-04
Relecture des lots 01–06 et de la réconciliation du README. Statut documentaire, aucune adoption.
| Candidat | Preuve acquise | Condition bloquante avant adoption |
|---|---|---|
| Hollowbrook / sept kits | distribution annoncée, campagne Work distincte | archive exacte, licences, tests, conformité et effort mesuré |
| Battle / Inventory | MIT code, versions 1.1/1.2 épinglées | formation, afflictions indépendantes, récompense atomique, sac commun, deux bagues, SQLite |
| Skill Tree | MIT 1.1 et Inventory embarqué vérifiés | archive 2.0 distincte, maîtrise personnelle et persistance |
| Crafting / Shop / Quest Log / Achievements | documentation éditeur | versions intégrées et licences exactes, forge au refuge, plans persistants, réputation, journal, récompense unique |
| Dialogue Manager | MIT 4.2, filtrage présent mais permissif par défaut | sources de confiance, mutations métier contrôlées, import sans .NET |
| QuestSystem | MIT 2.0.3 et gdUnit4 6.2.3 | anomalie quêtes répétables, export sans tests, récompense unique |
| Inventory Forge | MIT 1.2, schémas comparés | conversion bijective des IDs, outil auteur séparé |
| Modular Char | MIT 2.0, API examinée | ART-2D, morphologies, profils, tous slots |
| LimboAI / Beehave / Dialogic | pistes conditionnelles | lacune réelle puis version, licence, dépendances et tests |
| ORK4 | comparateur documentaire | essai comparable, coût et licence exacts avant achat |
| GAS / GLoot / ARPG / Taos / Skelerealms | réserves des lots 01–06 | pas d'intégration concurrente ; extraction ciblée uniquement si lacune |

Les risques historiques restent tracés. Les droits graphiques externes ne sont pas assimilés au MIT du code. Les contrôles de sécurité transitifs ne sont pas clos ; aucune absence de vulnérabilité certifiée. La présélection reste close ; qualification des distributions réellement retenues avant intégration, sans réauditer les alternatives écartées. Réconciliation exhaustive avec document maître encore à terminer ; grille 20/38/13,75/15 conservée faute de preuve suffisante pour repondérer. Recherche Internet avant tout choix.

## Réconciliation ciblée finale de la présélection — 2026-12-05
Document maître blob 809bad2bbde15787231b5ac2e4d1845e10c28b2a, lignes 134–178, 290–340, 4123–4127 et 4358–4362. Les six lots sont rapprochés des exigences suivantes ; aucune conformité runtime présumée.
| Exigence | Lots | Écart / contrôle d'adoption |
|---|---|---|
| Carte à nœuds, combat 2D | 01, 02, 06 | Ne pas reprendre exploration libre 3D de Hollowbrook ; conserver générateurs |
| Succession, mort définitive, réservistes | 04, 05, 06 | Persister monde et réservistes, niveau hérité mais classe et maîtrise nouvelles ; pas de résurrection automatique |
| Quêtes indépendantes et héros uniques | 04, 06 | Interrompre quêtes personnelles à la mort, conserver acquis ; aucun blocage de trame principale |
| Anatomie, HUD et ciblage | 01, 03 | Cibles par membre, inspection sans PA, blessures et prothèses visibles ; ART-2D conservé |
| Compétences et combos | 01, 02, 04 | Compatibilité armes, changement hors combat, interruption et PA ; aucun moteur concurrent |
| Sac commun et forge | 02, 05 | Grille unique, plans persistants, recyclage au refuge, pas d'usure ordinaire ; capacités provisoires non figées |
| Réputation et relations | 04, 05, 06 | Séparer réputation collective et affinités individuelles ; préserver acquis permanents |
| Persistance | 01–06 | SQLite métier unique ; transactions et reprise à qualifier |

Conclusion : réconciliation ciblée de la présélection terminée sur ces exigences ; pas audit exhaustif des 4416 lignes ni des PR gameplay parallèles. Les écarts deviennent conditions d'adoption, non nouvelles règles. La qualification Work et les contrôles de sécurité restent ouverts. Recherche Internet avant prochain choix. Aucun test ni fusion.
