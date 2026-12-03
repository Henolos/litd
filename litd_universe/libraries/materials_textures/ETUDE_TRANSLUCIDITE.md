# MAT-02-05 : Translucidité

**Bibliothèque :** Matériaux et textures / Paramètres PBR/conception. **Date :** 3 décembre 2026. **Statut :** étude documentaire rédigée ; application `experimental`, non testée. **Utilité :** pertinente. **Systèmes LITD :** Combat 2D et équipements modulaires. **Confiance :** élevée sur la distinction dans son domaine d’origine, moyenne sur le transfert ; effet et coût réels inconnus.

## Besoin LITD

Suggérer l’épaisseur d’une parure fictive ou d’un voile sans sacrifier sa silhouette ni imposer du rendu volumique.

## État des preuves

La transmission régulière d’un verre permet de discerner un arrière-plan ; la diffusion dans une matière translucide redistribue la lumière et peut la faire ressortir ailleurs. Le modèle de transport sous-surface de Jensen et al. traite ce déplacement. Une opacité alpha plus faible mélange le fond au sprite : ce n’est ni la diffusion interne ni une estimation de l’épaisseur. L’éclat local d’une normale n’est pas davantage un transport sous-surface.

## Comparaison, contre-exemples et limites

Un liseré peint peut suggérer une bordure mince sous contre-jour ; partout autour, il donne plutôt une impression d’émission. Le mélange alpha peut être utile à un tissu ajouré, mais un faux jade en transparence laisse lire à tort le motif du fond. Aucun nouveau shader n’est nécessaire pour le premier essai.

## Épreuve proposée, non exécutée

À taille HUD, comparer un échantillon opaque à liseré local, un mélange alpha et un aplat opaque. Répéter avec un fond à motif et un contre-jour opposé. Noter le matériau perçu, le faux halo d’affliction et le découpage du contour ; n’étendre l’effet que si le premier choix sépare matière et signal de gameplay.

## Sources, droits et revalidation

Corpus borné au besoin ci-dessus. Sources externes `REFERENCE_ONLY` : aucune illustration ni ressource importée, aucun droit de production inféré. Revalider sur changement de source, de version, de périmètre LITD ou à la première preuve expérimentale. Conserver le témoin et consigner un résultat négatif s’il invalide le transfert.

- [Jensen, Marschner, Levoy et Hanrahan, SIGGRAPH 2001](https://graphics.stanford.edu/~srm/publications/SG01-subsurf-abstract.html)
- [Godot 4.7, CanvasTexture et lumières 2D](https://docs.godotengine.org/en/4.7/classes/class_canvastexture.html)

[Synthèse de la rubrique](ETUDE_PARAMETRES_PBR_CONCEPTION.md) · [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md)
