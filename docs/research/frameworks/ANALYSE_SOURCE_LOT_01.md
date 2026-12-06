# Analyse source — lot 01
2026-12-04. Lecture statique, aucune exécution. Arbres récursifs complets (non tronqués), 13 fichiers récupérés, extraits de trois scripts examinés. Licences racine intégralement lues ; pas d'audit transitif ni de ressources tierces. 
| Dépôt | SHA | Version plugin vérifiée | Licence racine |
|---|---|---|---|
| BennyTheHeal/godot-turn-based-battle-kit | d8814a0be782de48061d03d57ec3e6286f930b2d | Battle 1.1.0, Inventory 1.2.0 | MIT |
| LiGameAcademy/godot_ability_system | 362fa1df1586ef0f39e1bd516398df26b241bc0c | 0.0.1, description Godot 4.7 | MIT |
| peter-kish/gloot | 6b09b87ac07a8536779ef1ab0fafc7e99830f948 | 3.0.2 | MIT |
| Menkos/inventory-forge | 93c4a3070f4475f85bfc38fdb0f121b521f97f61 | 1.2.0 | MIT |
| ClarkWain/godot-arpg-kit | f904748c9874a7201cc8c77ebb636fcd56f70297 | non vérifiée | MIT |

Sources reproductibles : https://github.com/<dépôt>/blob/<SHA>/LICENSE et chemins ci-dessous. MIT autorise usage commercial et modification avec conservation notices ; vérifier licences locales, art et dépendances avant redistribution.
## Constats de code
- GAS scripts/singletons/damage_calculator.gd (blob 39248b233b6444b10bfe881d10b5d0f9c305ce22) : stratégie DamageLogicStrategy injectable, résultat borné à zéro, calcul sans application selon commentaire. Interface Node/Dictionary : couplage à vérifier ; absence de stratégie valide retourne zéro. Candidat pour séparation formule/résolution, pas preuve de conformité.
- GLoot addons/gloot/core/inventory.gd (a1191e6f43c7fa20215be979d21fb01dae067169) : classe globale Inventory, Node @tool, InventoryItem, gestionnaires de piles/contraintes, protoset JSON, signaux. Setter protoset appelle clear() lors du remplacement : risque de perte lors d'une mise à jour en jeu, à tester. Ne pas remplacer catalogue vivant sans migration. Dépendances internes identifiées, transitives non auditées.
- ARPG scripts/combat/damage_calculator.gd (4ff19186def4c7c212503cfdc907661c89f1e48c) : RefCounted, modifie DamageInfo, randf() global pour critique, blocage retourne immédiatement 50 % du dommage de base, réactions vapeur/fonte/choc/surcharge/supraconduction. Incompatible tel quel avec règles LITD (pas de vapeur ni transformation ajoutée, blocage total et causalité distincte). Ne pas importer calculateur intact. RNG injecté et règles validées nécessaires. Commentaire « pur » ne garantit pas pureté : mutation et RNG observés.
- Battle Kit et Inventory Kit : plugin.cfg confirme versions et coexistence dans même dépôt, pas compatibilité runtime démontrée. Voir FRW-02-08 pour analyse historique.
- Inventory Forge : plugin.cfg confirme éditeur de base objets ; schéma export et dépendances non inspectés. 
## Matrice d'assemblage (hypothèses)
Battle+Inventory : intégration annoncée, vérifier Work. Battle+GAS : chevauchement dégâts/attributs/effets, adaptateur ou extraction sélective uniquement. Inventory+GLoot : alternatives, pas deux propriétaires d'état ; vérifier collisions class_name. Inventory Forge+Inventory : complément édition/runtime, conversion JSON à qualifier. ARPG+Battle : extraction sélective seulement, règles incompatibles. SQLite : persistance métier unique, aucune garantie de transaction disque déduite des plugins.
## Suite
Vérifier classes globales, autoloads, dépendances et licences locales ; comparer schémas JSON et contrats de sauvegarde. Réutiliser tests existants ; aucune nouvelle campagne Hollowbrook. Avant arbitrage rechercher sur Internet. Aucun achat ni adoption.
