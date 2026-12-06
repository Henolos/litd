# Bibliothèque technique LITD — frameworks et composants
Date : 2026-12-04. Statut : inventaire initial, REFERENCE_ONLY. Rattaché au registre AGD et à la PR #688 ; ne modifie pas les 19 bibliothèques encyclopédiques. Aucun achat, import ou choix de moteur autorisé par cette fiche. Work qualifie Hollowbrook ; ne pas dupliquer cette campagne.

## Contrat et critères
Mode standard, risque faible (documentation réversible). Première passe bornée à 20 domaines : index et sources (20 %), fiches comparatives (40 %), licences/version/dépendances vérifiées (25 %), relecture et raccordement au registre (15 %). Les fiches ci-dessous sont un inventaire de départ, non une qualification. Les liens non recontrôlés aujourd'hui sont des pistes issues des recherches antérieures. Avant adoption : épingler SHA/version, vérifier LICENSE et droits des assets séparément, dépendances transitives et vulnérabilités, mesurer temps d'adaptation et exécuter les tests existants. Aucun score de performance inventé. Avant tout nouvel arbitrage, rechercher sur Internet et présenter les sources.

## Inventaire par domaine
| ID | Domaine | Candidats et sources | Application et limite |
|---|---|---|---|
| FRW-01 | RPG complet | [Hollowbrook](https://elliottfhotmailfr.itch.io/rpg-template-25d-godot), [ORK](https://orkframework.com/), [GDQuest](https://github.com/gdquest-demos/godot-open-rpg), [Taos](https://github.com/JoseMHR/TaosGameMaker) | Comparer boucle jouable et temps réel d'adaptation ; Work traite Hollowbrook. |
| FRW-02 | Combat | [Battle Kit](https://github.com/BennyTheHeal/godot-turn-based-battle-kit), [JRPG addon](https://github.com/LeviOS31/JRPG-turn-based-combat-addon-Godot) | Formation, ciblage, ordre des tours, symétrie héros/ennemis ; vérifier contrats existants. |
| FRW-03 | Stats et compétences | [LiGameAcademy GAS](https://github.com/LiGameAcademy/godot_ability_system), [OctoD](https://github.com/OctoD/godot-gameplay-abilities), [Gameplay Attributes](https://github.com/danielbernard/godot-gameplay-attributes) | Un seul propriétaire des caractéristiques ; durée en tours et non secondes. |
| FRW-04 | Afflictions | GAS, Battle Kit | Immunité absolue aux afflictions, distinction dégâts/afflictions, causalité blessure ; COM-BENCH T01–T12. |
| FRW-05 | Éléments | Battle Kit, GAS | Préserver règles LITD, rebonds bornés à la ligne, aucune transformation d'état ajoutée. |
| FRW-06 | Inventaire | Inventory Kit (inclus Battle Kit), [GLoot](https://github.com/peter-kish/gloot), [Expresso](https://github.com/expressobits/inventory-system) | Deux bagues, identité des objets, transactions et équipement modulaire. |
| FRW-07 | Progression | [Skill Tree Kit](https://elliottfhotmailfr.itch.io/), GAS | Prérequis, attribution/révocation, pas de double calcul des stats. |
| FRW-08 | Commerce/fabrication/butin | [suite BennyTheHeal](https://elliottfhotmailfr.itch.io/), [Height Loot Lab](https://heightgaming.itch.io/height-loot-lab) | Conservation des ressources, récompenses atomiques, probabilités. |
| FRW-09 | Quêtes/dialogues | [QuestSystem](https://github.com/shomykohai/quest-system), [Dialogue Manager](https://github.com/nathanhoad/godot_dialogue_manager), [Ink](https://www.inklestudios.com/ink/) | Identifiants stables, conditions, sauvegarde cohérente. |
| FRW-10 | Factions/IA | [Skelerealms](https://github.com/SlashScreen/skelerealms), [LimboAI](https://github.com/limbonaut/limboai), [Beehave](https://github.com/bitbrain/beehave) | Décisions reproductibles, ne pas introduire IA temps réel inutile. |
| FRW-11 | Personnages modulaires | [Modular Char](https://github.com/godot-x/modular-char) (piste à confirmer), [PixelDoll](https://github.com/Shilo/PixelDoll) (piste à confirmer) | Tester profils, points d'attache, morphologies, équipement sans remplacement des originaux. |
| FRW-12 | Animation | [Godot Skeleton2D](https://docs.godotengine.org/en/stable/classes/class_skeleton2d.html), [Spine](https://esotericsoftware.com/) | Comparer rig existant, déformation, coût licence/runtime ; aucun achat. |
| FRW-13 | Édition contenu | [Pandora](https://github.com/bitbrain/pandora), Edit Resources as Table (source exacte à retrouver) | Import/export JSON, validation des IDs, édition massive, éviter verrouillage. |
| FRW-14 | Procédural | [Gaea](https://github.com/gaea-godot/gaea), [RogueBasin](https://www.roguebasin.com/) | Références algorithmiques uniquement ; conserver générateurs LITD. |
| FRW-15 | Cartographie | [STS Map Generator](https://github.com/yurkth/stsmapgen), [Tiled](https://www.mapeditor.org/), [LDtk](https://ldtk.io/) | Comparer connectivité et déterminisme, pas de remplacement décidé. |
| FRW-16 | UI/accessibilité | [Godot Core System](https://github.com/LiGameAcademy/godot_core_system), [GATO](https://github.com/nokorpo/gato-godot-accessibility-toolkit) | Commandes, paramètres, contraste, échelle, transitions. |
| FRW-17 | Shaders/VFX | [Godot Shaders](https://godotshaders.com/), [Shadertoy](https://www.shadertoy.com/) | Licence par shader, profil GPU, lisibilité, réduction flashes. |
| FRW-18 | Audio | [FMOD](https://www.fmod.com/), [Freesound](https://freesound.org/) | Licence par ressource et runtime ; conserver banques et paramètres existants. |
| FRW-19 | Persistance | [godot-sqlite](https://github.com/2shady4u/godot-sqlite), [SQLite](https://sqlite.org/) | SQLite validé ; pas de second gestionnaire de sauvegarde. |
| FRW-20 | Tests/équilibrage | [GUT](https://github.com/bitwes/Gut), [GdUnit4](https://github.com/MikeSchulze/gdUnit4), [Height Loot Lab](https://heightgaming.itch.io/height-loot-lab) | Réutiliser gameplay_lab et contrôleurs ; comparer distributions et graines. |

## Fiches approfondies initiales (sources reconsultées le 2026-12-04)
### FRW-03/04 — LiGameAcademy GAS
Source : https://github.com/LiGameAcademy/godot_ability_system ; https://github.com/LiGameAcademy/godot_ability_system/blob/main/plugin.cfg ; https://github.com/LiGameAcademy/godot_ability_system/blob/main/docs/ability_system.md
README annonce MIT, Godot 4.5+, composants attributs/vitaux/statuts/compétences, effets et arbres comportementaux. plugin.cfg affiche 0.0.1 ; version publiée et SHA non épinglés. API en évolution selon auteur. Cooldown documenté en secondes : incompatibilité potentielle avec les tours. Transformations de statuts disponibles mais non autorisées pour LITD. Épreuve : durée exacte en tours, immunité indépendante, blocage total, rejeu déterministe, aucun effet de présentation sur résolution. Comparer à Battle Kit avant adoption ; ne pas superposer deux moteurs d'effets. Coût licence annoncé nul, coût adaptation inconnu.
### FRW-03 — OctoD
Sources : https://github.com/OctoD/godot-gameplay-abilities ; https://store.godotengine.org/asset/octod/godot-gameplay-abilities/
MIT annoncé, Godot 4.4 minimum, version signalée instable. Ability/AbilityContainer/RuntimeAbility ; attribution et révocation, activation conditionnelle. GDExtension, compilation SCons et sous-modules : vérifier binaires Windows/Linux et ABI. Comparer coût de portage au contrôle natif de Battle Kit. Aucun test exécuté.
### FRW-03 — Gameplay Attributes
Source : https://github.com/danielbernard/godot-gameplay-attributes/blob/main/docs/ability-system.md
Documentation décrit conditions d'attribution par tags et carte d'attributs optionnelle. Licence, version et dépendances à vérifier. Épreuve : compétence non possédée refusée, révocation, prérequis, sauvegarde/reprise sans double attribution.
### FRW-16 — Godot Core System
Source : https://github.com/LiGameAcademy/godot_core_system
MIT annoncé ; services indépendants de transition, entrées, paramètres, événements, machines à états et stockage JSON. Auteur rapporte validation Godot 4.7.2 Windows x64 ; non reproduite. Extension native Windows pour remplacement de fichier. Ne pas adopter CoreSaveStore comme sauvegarde métier : SQLite reste le choix validé. Épreuve : transitions concurrentes refusées, commandes conflictuelles, conservation manette, nettoyage abonnements. Comparer aux services LITD existants.
### FRW-01 — Démonstration LiGameAcademy
Source : https://github.com/LiGameAcademy/godot_simple_arpg_demo
README décrit exploration, dialogues, quêtes, talents, équipements et inventaire par instances. Orientation ARPG ; licence des ressources, versions, intégration et tests à vérifier. Référence d'assemblage alternative, pas de migration proposée.

## Reprise
Prochaine passe : vérifier sources exactes FRW-11/12/13, licences et versions, comparer rig existant et édition tabulaire. Puis approfondir les autres domaines sans répéter la qualification Hollowbrook. Aucun test runtime, audit de dépendances complet ou validation commerciale effectué. Aucun outil nouveau créé.

## Études complémentaires enregistrées
- [FRW-02 à 08](FRW-02-08_COMBAT_ECONOMIE.md)
- [FRW-11 à 13](FRW-11-12-13_PERSONNAGES_ANIMATION_CONTENU.md)
- [FRW-09/10/14–20](FRW-09-10-14-20_SYSTEMES_COMPLEMENTAIRES.md)

## Index consolidé et clôture de la présélection — 2026-12-04
- [Lot 01 — sources et licences](ANALYSE_SOURCE_LOT_01.md)
- [Lot 02 — cohabitation](ANALYSE_SOURCE_LOT_02_COHABITATION.md)
- [Lot 03 — licences et animation](ANALYSE_SOURCE_LOT_03_LICENCES_ANIMATION.md)
- [Lot 04 — quêtes et progression](ANALYSE_SOURCE_LOT_04_QUETES_PROGRESSION.md)
- [Lot 05 — distributions économiques](ANALYSE_SOURCE_LOT_05_ECONOMIE_DISTRIBUTIONS.md)
- [FRW-01 — comparatif ORK/Hollowbrook](FRW-01_COMPARATIF_ORK_HOLLOWBROOK.md)
- [Lot 06 — lacunes ORK](ANALYSE_SOURCE_LOT_06_LACUNES_ORK.md)
- [Sélection conditionnelle](SELECTION_CANDIDATS_LITD.md)

Réconciliation ciblée avec document maître blob 5cbbd71772a6428e805626ac193d2d615abc9b39 : V8.1 arbitrages 1,4–10 (carte à noeuds, combat 2D, succession, réputation, quêtes), V8.2 arbitrages 11–36 (maîtrise personnelle et journal), V8.3 arbitrages 37–40 (invariants, migrations, récupération et Windows), section D §6 (sac commun unique en grille, forge au refuge, plans persistants, recyclage limité), ECO-12/STR-13 et simulation hybride validée (factions et monde). Les kits ne démontrent pas ces règles spécifiques ; elles restent des conditions d'adaptation. Classes et factions ne sont pas de simples options à supprimer : les besoins déjà validés priment. Aucun changement de règle.
Présélection documentaire close pour décision conditionnelle, pas qualification complète des 20 domaines ni audit transitif. Les mentions historiques « reprise » et versions non épinglées sont conservées ; les lots ultérieurs les précisent. Décision moteur suspendue aux preuves Work et comparaison ORK. Ne rouvrir recherche générale que sur lacune bloquante ou preuve nouvelle. Avant choix rechercher Internet. Aucun achat, import, fusion ou test. Les 19 bibliothèques encyclopédiques et compteurs restent indépendants.

## Bilan borné de sécurité documentaire — 2026-12-05
Recherche publique ciblée : https://github.com/godotengine/godot/security (index ancien de deux mois) et https://github.com/godot-gdunit-labs/gdUnit4/security (quatre mois) affichent zéro avis publié ; cela ne certifie aucune version. https://github.com/BennyTheHeal/godot-turn-based-battle-kit confirme Inventory Kit embarqué et installation des deux addons, sans preuve de sécurité. Recherche d'avis ciblée sans résultat pertinent supplémentaire ; couverture non exhaustive. Le lot 04 documente le filtrage permissif de Dialogue Manager et les risques CI/export QuestSystem. Le registre de sélection consolide les conditions d'adoption et la réconciliation ciblée du document maître (commit cc9f8464d8514f7bea4fa559667e0559d9e51201). Présélection close, bibliothèque exploitable en référence uniquement. Critère initial licences/version/dépendances non intégralement satisfait : archives exactes Hollowbrook et kits récents, dépendances résolues, vulnérabilités et droits externes restent ouverts. Ne pas déclarer 100 % ni rouvrir les candidats écartés. Ces contrôles sont obligatoires avant adoption des distributions retenues ; aucun nouveau laboratoire ni duplication de Work. Pondération conservée 20/38/13,75/15 = 86,75 %, estimation. Recherche Internet avant prochain choix. Aucun test, achat ou fusion.
