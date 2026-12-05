# MAT-02-08 : Échelle du motif

**Bibliothèque :** Matériaux et textures / Paramètres PBR/conception. **Date :** 3 décembre 2026. **Statut :** étude documentaire rédigée ; application `experimental`, non testée. **Utilité :** prioritaire. **Systèmes LITD :** Combat 2D et équipements modulaires. **Confiance :** élevée sur la distinction dans son domaine d’origine, moyenne sur le transfert ; effet et coût réels inconnus.

## Besoin LITD

Empêcher moiré et scintillement des trames, gravures et ornements chinois interprétés quand la caméra ou le rig redimensionne une pièce.

## État des preuves

Le filtrage reconstruit un signal à partir des texels ; quand plusieurs périodes entrent dans un pixel, un motif fin peut se transformer en fréquences visibles erronées. PBRT distingue empreinte et filtrage ; Godot distingue notamment interpolation linéaire et modes à mipmaps. L’interpolation seule ne garantit pas la stabilité à forte réduction ; les mipmaps exigent une chaîne générée et un mode cohérent.

## Comparaison, contre-exemples et limites

Un motif stable peut tout de même devenir illisible après filtrage. Ne pas agrandir arbitrairement un motif historique, ni changer globalement l’import de toutes les interfaces : comparer d’abord une version dessinée pour la taille jouée, moins dense, et une version filtrée de l’original. Auditer répétition et repérage de faction en plus du scintillement.

## Épreuve proposée, non exécutée

Utiliser une même bande sur une pièce articulée : A motif détaillé, B motif simplifié, C A filtré avec mipmaps. Capturer les tailles et positions sous-pixel effectivement rencontrées et une boucle animée ; tenir durée et inspectabilité constantes. Comparer la reconnaissance du motif, la stabilité et le coût mémoire, sans fixer de seuil de texels avant mesure.

## Sources, droits et revalidation

Corpus borné au besoin ci-dessus. Sources externes `REFERENCE_ONLY` : aucune illustration ni ressource importée, aucun droit de production inféré. Revalider sur changement de source, de version, de périmètre LITD ou à la première preuve expérimentale. Conserver le témoin et consigner un résultat négatif s’il invalide le transfert.

- [Pharr, Jakob et Humphreys, PBRT 4e éd., filtrage des textures](https://pbr-book.org/4ed/Textures_and_Materials/Texture_Sampling_and_Antialiasing)
- [Godot 4.7, CanvasItem et filtrage](https://docs.godotengine.org/en/4.7/classes/class_canvasitem.html)
- [Smithsonian, plat de laque sculptée S1987.395](https://collections.si.edu/search/detail/edanmdm%3Afsg_S1987.395)

[Synthèse de la rubrique](ETUDE_PARAMETRES_PBR_CONCEPTION.md) · [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md)
