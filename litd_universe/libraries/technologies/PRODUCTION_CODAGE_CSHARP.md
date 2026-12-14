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

## Manuel de référence · apprendre C# hors moteur

C# est le **langage** ; Roslyn est le compilateur ; le SDK .NET fournit les outils de construction ; le framework cible détermine quelles API sont disponibles. L'IDE aide à écrire et à déboguer mais ne décide pas de la compatibilité. Pour apprendre : créer un projet console (`dotnet new console`), le lancer (`dotnet run`), puis créer un projet de tests indépendant. Examiner `dotnet --info`, `TargetFramework` et, si nécessaire, `LangVersion`. Figer le SDK dans `global.json` pour reproduire une preuve ; éviter `latest` sur un projet partagé. [Guide C#](https://learn.microsoft.com/en-us/dotnet/csharp/) · [Configuration de version](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version).

| Domaine | À apprendre et à pratiquer | Subtilité qui change le résultat |
|---|---|---|
| Syntaxe et exécution | Variables, portée, `const` / `readonly`, opérateurs, chaînes interpolées, `if`, `switch`, boucles, méthodes, expressions et exceptions. | `var` ne rend pas le type dynamique. Vérifier la priorité des opérateurs et le court-circuit de `&&` / `||`. |
| Nombres et conversions | Types entiers, `float`, `double`, `decimal`, conversions, `checked`, `TryParse`, unités. | `5 / 2` vaut 2 avec deux entiers. Définir une règle d'arrondi ; éviter l'égalité directe de flottants calculés. Séparer culture d'affichage et de stockage. |
| Types et mémoire | Valeur/référence, classe, structure, enum, tuple, record, boxing, `ref` / `in` / `out`. | Copier une structure copie ses champs, pas les objets référencés. Un record n'est pas forcément immuable en profondeur. `default` d'un enum peut être sans signification métier. |
| Nullabilité et erreurs | `T?`, `?.`, `??`, analyse de flux, résultats attendus, `try/catch/finally`, `using` / `IDisposable`. | `!` supprime un avertissement sans tester la valeur. Ne pas utiliser une exception pour chaque action refusée ; ne pas masquer une défaillance de sauvegarde. |
| Objets et contrats | Encapsulation, champs/propriétés, constructeurs, interfaces, classes abstraites, composition, visibilité, surcharge et redéfinition. | `override` et `new` ne font pas le même choix à l'exécution. Un état partagé `static` peut fausser un test ou survivre au mauvais moment. |
| Génériques et collections | Contraintes, variance, tableau, liste, dictionnaire, ensemble, pile et file. Choisir selon ordre, recherche, unicité et coût. | Une collection en lecture seule n'implique pas que sa source est immuable. Ne pas coder l'ordre de résolution métier à partir de l'ordre d'un dictionnaire. `Equals` et `GetHashCode` doivent être cohérents. |
| Délégués, événements et LINQ | Délégués, lambdas, captures, abonnement/désabonnement, projection, filtrage, groupement, agrégation. | Une requête LINQ peut être évaluée à chaque parcours ; matérialiser volontairement un instantané. Une fermeture capture une variable, pas toujours sa valeur au moment voulu. |
| Pattern matching et API | Motifs de type, relationnels, propriétés et listes ; expressions `switch`, extension methods, attributs et réflexion. | Un motif qui ne couvre pas un nouvel état peut introduire un défaut. Compléter tests de cas limites et éviter la réflexion non qualifiée sur cible AOT. |
| Asynchronisme et concurrence | `Task`, `async/await`, annulation coopérative, timeouts, synchronisation, files de travail et erreurs différées. | `async` ne crée pas automatiquement un thread. Éviter `.Result` et `.Wait()` dans une interface ; réserver `async void` aux frontières qui l'exigent et observer les exceptions. |
| Données et I/O | Flux, fichiers, JSON, DTO, versions de schéma, validations, compatibilité ascendante, nettoyage d'une ressource. | Parser des données n'est ni les autoriser ni les rendre durables. JSON pour l'échange, transaction pour les garanties de persistance ; concepts distincts. |
| Qualité et performance | Tests unitaires et d'intégration, logs structurés, débogueur, analyseurs, profiling, allocations et complexité. | Ne pas commencer par `Span<T>`, `unsafe`, pooling ou parallélisme : mesurer d'abord. Un benchmark micro ne valide pas un build entier. |
| Interopérabilité avancée | Assemblies, NuGet, compilation conditionnelle, génération de code, P/Invoke, AOT et trimming. | Distinguer compile-time, runtime et déploiement. Une API présente sur le PC peut manquer sur la cible ; vérifier sur le build et versionner les dépendances. |

### Repères par version et nouveautés

Synthèse, non substitutive aux [notes complètes et à l'historique officiel](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-version-history). Les périodes indiquent l'introduction d'outils, pas leur disponibilité dans Unity.

| Version | Repères et incidences |
|---|---|
| 1 à 3 | Socle objet ; génériques, itérateurs et types nullables en 2 ; lambdas, méthodes d'extension et LINQ en 3. |
| 4 à 6 | `dynamic` et arguments nommés/facultatifs ; `async/await` en 5 ; interpolation, `nameof` et `?.` en 6. |
| 7 à 9 | Tuples, déconstruction et premiers motifs ; interfaces avec implémentations par défaut, références nullables et flux asynchrones en 8 ; records, `init` et motifs enrichis en 9. |
| 10 et 11 | Namespaces de fichier, `global using`, record structs ; ensuite `required`, chaînes brutes, motifs de liste et membres statiques abstraits d'interfaces. |
| 12 et 13 | Constructeurs primaires, expressions de collection, tableaux intégrés et paramètres de lambda optionnels ; puis `params` élargi, nouveau type de verrou, propriétés partielles et règles `ref struct` enrichies. Un constructeur primaire de classe ordinaire ne crée pas automatiquement des propriétés. |
| [14 / .NET 10](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14) | Membres d'extension (dont propriétés), affectation conditionnelle à null, `nameof` sur génériques non fermés, conversions Span, modificateurs de lambda, propriétés avec `field`, événements/constructeurs partiels, opérateurs d'affectation composée personnalisés. Le SDK documente aussi les directives des applications mono-fichier. |
| [15 / .NET 11](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15) | Arguments des expressions de collection avec `with(...)`, unions, hiérarchies fermées, indexeurs d'extension, `break`/`continue` étiquetés, membres d'interface statiques non virtuels sur des runtimes plus anciens. **Nouvelles règles de sûreté mémoire : préversion**, distincte de la version stable documentée. Ne pas activer la préversion par défaut. |

**Lecture Unity.** Le [manuel Unity 6.0](https://docs.unity3d.com/6000.0/Documentation/Manual/csharp-compiler.html) indique C# 9 avec restrictions. Il ne faut pas utiliser des records destinés à sa sérialisation ; le support de `init` a des conditions supplémentaires. Vérifier séparément compilateur, bibliothèques et moteur de build pour la version et la cible réellement retenues. Un exemple C# 15 appartient à un projet d'apprentissage .NET séparé, pas au code d'un projet Unity 6.0.

### Exercices progressifs et critères observables

1. **Console.** Construire une commande de sélection de cible avec un identifiant typé ; rejeter une saisie vide, inconnue ou hors bornes sans modifier l'état.
2. **Collections et règles.** Construire une file de tours ordonnée explicitement. Les mêmes entrées donnent la même trace ; une égalité de priorité ne dépend pas d'un dictionnaire.
3. **Séparation du combat.** Définir le contrat pédagogique `Resolve(state, command, randomSource) → résultat + événements`. Une animation lit ces événements ; elle ne réapplique pas l'impact. Injecter une source aléatoire contrôlée pour les tests. Comparer les résultats intermédiaires, pas seulement la victoire finale.
4. **Données.** Enregistrer puis recharger un DTO versionné fictif. Tester champ manquant, version inconnue et fichier invalide. L'exercice ne teste pas l'atomicité : celle-ci exige des scénarios transactionnels distincts.
5. **Maintenance.** Désabonner une vue détruite, annuler un chargement devenu inutile et mesurer les allocations avant/après un changement, avec la même charge.
6. **Veille.** Essayer un motif d'union ou d'extension dans un projet .NET isolé ; consigner SDK, résultat, limites et alternative utilisable dans Unity. Cet exercice ne change ni règle ni choix d'architecture de LITD.

Sources complémentaires : [sérialisation .NET](https://learn.microsoft.com/en-us/dotnet/standard/serialization/system-text-json/overview), [atomicité SQLite](https://www.sqlite.org/atomiccommit.html). Parcours et exemples pédagogiques, non exécutés. Revalider ce chapitre à chaque nouvelle version C# stable ou changement du compilateur moteur ; distinguer notes officielles et résultats locaux.
