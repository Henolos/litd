# Codage en C# · développement de LITD

- Date de qualification documentaire : 2026-12-14.
- Domaine : Technologies de production / programmation et tests. Hors technologies de l’univers.
- Utilité : pertinente pour les laboratoires de gameplay et l’étude d’un moteur. Statut : `experimental`. Confiance haute sur le langage et les outils documentés, moyenne sur le transfert à LITD, non mesuré.

## Sous-thèmes

1. **Types, valeurs et nullabilité.** Utiliser les types et énumérations pour nommer tours, rangs et résultats. En test, distinguer une cible absente d’une cible invalide. La nullabilité améliore l’analyse statique ; elle ne remplace ni la validation des données ni des tests.
2. **Données et règles.** Séparer état, commande, résultat et présentation. Comparer classes ordinaires et types à égalité par valeur pour les instantanés ; vérifier la compatibilité avec la version de C# réellement prise en charge avant de retenir un type.
3. **Combat déterministe.** Rejouer un même état initial, une même graine et les mêmes commandes ; comparer une trace de tours, rangs et afflictions au laboratoire de référence. Ni la cadence d’affichage ni la durée d’une animation ne doivent commander une règle exprimée en tours.
4. **Données persistantes et erreurs.** Documenter format, version de schéma, validations d’entrée et traitement des états invalides. Un aller-retour de sérialisation seul ne démontre ni atomicité ni reprise après interruption ; ne remplace pas le chantier SQLite.
5. **Tests et dépendances.** Isoler les règles testables sans moteur, rejouer les cas limites, figer le SDK et les dépendances du témoin. Une réussite avec `dotnet test` ne prouve ni l’intégration Unity ni la compatibilité de son environnement d’exécution.

## Sources et limites

- Microsoft Learn : [types record](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records), [nullabilité](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/), [tests .NET](https://learn.microsoft.com/dotnet/core/testing/).
- [Thème Unity](PRODUCTION_UNITY_LITD.md) : frontière entre règles et intégration à éprouver, sans transposer automatiquement les API .NET récentes.
- Sources de référence uniquement ; pas de code, d’asset ou de dépendance importés. Vérifier les licences de toute future dépendance.

## Qualification proposée

Sur un prototype isolé, comparer la trace d’un cas existant du laboratoire à sa transcription C# : ordre des tours, actions acceptées/refusées, décompte d’une affliction. Introduire volontairement une divergence pour vérifier que la comparaison l’attrape. Prérequis : un oracle de référence identifié par commit et des entrées identiques. Aucun code écrit ni test exécuté ici. Revalider après changement du SDK, du moteur cible, de l’oracle ou des règles concernées.
