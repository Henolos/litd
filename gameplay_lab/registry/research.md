# GAMEPLAY-LAB-01 — Sources et décisions d'architecture

## Recherche vérifiée le 2026-12-02

- Riot Games, Automated Testing for League of Legends: https://www.riotgames.com/en/news/automated-testing-league-legends — séparation exécuteur/adaptateurs/scénarios, maturation des tests, tests bloquants et CI.
- Riot Games, Determinism: https://www.riotgames.com/en/news/determinism-league-legends-fixing-divergences — rejeu de parties et contrôle des divergences.
- EA SEED: https://www.ea.com/seed/news/seed-ml-research-aaa-game-testing — agents et exploration automatisée ; apprentissage automatique différé pour LITD.
- GdUnit4: https://godot-gdunit-labs.github.io/gdUnit4/latest/faq/ci/ — tests Godot et CI ; compatibilité exacte à vérifier avant adoption.

## Adaptations LITD (propositions, non-validation technique)
Orchestrateur commun, adaptateurs isolés, registre modulaire, maturation des scénarios, tests bloquants distincts des expériences, rejeu déterministe, puis validation Godot réelle. Les quinze modules constituent un découpage propre à LITD. Préférer des bots déterministes avant les agents apprenants. Aucun changement de gameplay. Les tests humains restent nécessaires. Rechercher et comparer les options pertinentes avant chaque nouveau choix technique, conformément à la méthode V2.3.
