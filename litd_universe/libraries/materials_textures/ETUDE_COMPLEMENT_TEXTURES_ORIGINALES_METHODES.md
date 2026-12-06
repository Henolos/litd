# MAT-C73 : Création procédurale ou photographique des textures originales

**Bibliothèque :** Matériaux et textures / Compléments hors index. **Date :** 4 décembre 2026. **Statut :** étude documentaire rédigée ; application `experimental`, non testée. **Systèmes LITD :** production d’actifs et contrôle de provenance. **Utilité :** prioritaire pour les essais visuels ou de production envisagés. **Confiance :** élevée sur la distinction des cas documentés ; moyenne sur le transfert pictural, non mesuré.

## Besoin LITD

Comparer une texture procédurale originale et une photographie propre, sans intégrer d’image tierce ni créer un nouveau registre.

## État des preuves, comparaison et contre-exemples

La documentation Godot distingue une texture produite depuis une ressource NoiseTexture2D et l’import d’une image. La génération permet des variations reproductibles, mais un bruit seul n’explique ni matière ni provenance ; la photo originale donne des irrégularités situées, mais éclairage, cadrage et droits visibles dans le contenu doivent être contrôlés. Le choix peut être hybride sans déplacer le classement : fichier source, intrants, export et droits restent documentés suivant MAT-04.

## Épreuve proposée, non exécutée

Comparer une texture procédurale à graine consignée et une photo propre fictive sur le même échantillon de décor. Mesurer temps d’itération, reproductibilité, lisibilité, coutures et facilité d’audit ; n’importer aucune ressource au stade de l’étude.

## Sources, conditions de réemploi et de revalidation

Corpus borné à la question : documentation institutionnelle, scientifique ou de collections, sans prétendre identifier les matières d’après un seul trait visuel. Sources externes `REFERENCE_ONLY` : aucune image, texture ni autre ressource incorporée, aucun droit d’exploitation inféré. Réexaminer sur changement d’attribution, d’échelle de vue, d’éclairement, de destination de production ou à la première preuve expérimentale. Si l’épreuve contredit le transfert, consigner le témoin et garder le cas sans adoption.

- [Godot 4.7, NoiseTexture2D](https://docs.godotengine.org/en/4.7/classes/class_noisetexture2d.html)
- [Godot 4.7, import d’images](https://docs.godotengine.org/en/4.7/tutorials/assets_pipeline/importing_images.html)
- [Godot 4.7, shaders CanvasItem et mélange](https://docs.godotengine.org/en/4.7/tutorials/shaders/shader_reference/canvas_item_shader.html)

[Recoupement de la bibliothèque](BILAN_RECONCILIATION_MATERIAUX.md) · [Registre des compléments](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md#réconciliation-des-autres-documents-matériaux-et-textures)
