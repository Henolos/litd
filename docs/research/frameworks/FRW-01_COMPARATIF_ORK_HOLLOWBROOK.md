# FRW-01 — ORK 4 / Hollowbrook / Inventory Kit Complete
2026-12-04. Comparaison documentaire, pas qualification. Sources https://orkframework.com/features/ ; https://orkframework.com/guide/documentation/features/ ; https://orkframework.com/guide/ork4/ork4-documentation/section-combatants/factions-and-faction-benefits/ ; https://orkframework.com/guide/ork4/ork4-documentation/section-content/quests-and-quest-tasks/ ; https://elliottfhotmailfr.itch.io/ ; https://elliottfhotmailfr.itch.io/rpg-template-25d-godot ; lot 05 pour Complete.
Hollowbrook page indexée 2 novembre v1.3.0, ne pas confondre avec v1.9.0 rapportée précédemment mais non confirmée ici. Sept kits câblés, sauvegardes, menus, village 3D, audio, réglages. Code MIT annoncé, KayKit CC0, UI/icônes licence distincte, divulgation IA. Complete v1.0 selon lot 05 : économie/inventaire/survie/craft/loot/commerce ; pas remplacement RPG complet. Comparer versions embarquées et API après retour Work, pas superposer deux inventaires.
| Domaine | Hollowbrook/Complete | ORK 4 | Lacune ou action |
|---|---|---|---|
| Combat tour par tour | Hollowbrook | Oui | formations et règles LITD |
| Inventaire/équipement | Les deux | Oui | un seul état |
| Craft/commerce/loot | Les deux, Complete approfondi annoncé | Oui | transactions SQLite |
| Progression | Skill Tree Kit | Research trees/classes | classes et règles de progression à comparer |
| Quêtes | Quest Log Kit : objectifs, chaînes, récompenses, tracker, journal annoncés | tâches, conditions, états, récompenses, navigation | échec, embranchements et persistance à vérifier |
| Succès | Achievements Kit : stats, secrets, récompenses, notifications, pont Steam annoncé | équivalent spécifique non établi | optionnel, pas priorité |
| Dialogues | démo Hollowbrook, profondeur inconnue | schematics | Dialogue Manager si lacune |
| Factions | réputation marchands annoncée Complete, système global non démontré | sympathies inter-factions, bénéfices, changements | Skelerealms référence, modèle LITD |
| IA | Battle Kit | éditeur IA à noeuds | LimboAI/Beehave si besoin |
| Formules | scripts | éditeur à noeuds | conserver formules LITD, pas recréer éditeur universel |
| Événements/cinématiques | intégration démo | schematics | Dialogue Manager + AnimationPlayer, événements ciblés |
| UI/paramètres | menus démo | HUD et menus configurables | adapter UI LITD |
| Sauvegardes | fichiers/slots annoncés | système intégré | SQLite choix conservé |
| Cartes/donjons | démo, pas générateur LITD | zones/téléports, pas équivalence démontrée | générateurs propres |
| Animation modulaire | modèles démo | animation combatants | ART-2D propre |
Priorité : comparer résultats Work, couvrir uniquement lacunes nécessaires, ne pas reproduire ORK entier. Aucun benchmark temps ni parité revendiqués. Quest Log/Achievements : descriptions éditeur seulement, versions/licences archives et API non inspectées. ORK Godot planifié sans date confirmée https://orkframework.com/ork-4-beta/. Avant choix rechercher Internet. Aucun achat ni adoption.
