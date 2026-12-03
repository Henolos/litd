# MAT-02-01 : Couleur sèche

**Bibliothèque :** Matériaux et textures / Paramètres PBR/conception. **Date :** 3 décembre 2026. **Statut :** étude documentaire rédigée ; application `experimental`, non testée. **Utilité :** prioritaire. **Systèmes LITD :** Combat 2D et équipements modulaires. **Confiance :** élevée sur la distinction dans son domaine d’origine, moyenne sur le transfert ; effet et coût réels inconnus.

## Besoin LITD

Distinguer à distance de combat une pièce de cuir, un textile et une surface laquée, même lorsque leurs teintes nominales sont voisines.

## État des preuves

Le modèle de glTF encode la couleur de base RGB en sRGB et traite séparément rugosité, métallicité et normale. Une photo éclairée contient en revanche des ombres, des réflexions et une balance des blancs. La texture diffuse peinte d’un CanvasTexture peut conserver ce modelé, mais ne doit pas être décrite comme un albédo mesuré. Comparer couleur de matière, valeur peinte et modulation par la scène.

## Comparaison, contre-exemples et limites

Pour les bustes, un jeu de grandes masses peut rester plus lisible qu’une albédo neutre sous une lumière faible ; inversement des ombres très cuites risquent de se contredire avec Light2D. La surface laquée chinoise sert de référence de distinction matière/décor, pas de palette officielle. Conserver un témoin désaturé, car la teinte seule disparaît facilement sur fond sombre.

## Épreuve proposée, non exécutée

Sur trois pièces originales, peindre A avec des ombres intégrées et B avec moins d’écart entre clair et sombre ; garder le contour identique. Faire associer chaque pièce à sa famille sous un fond froid et un fond chaud et vérifier les valeurs en gris. Préférer la variante la moins coûteuse qui garde l’identification sans déplacer le regard du visage.

## Sources, droits et revalidation

Corpus borné au besoin ci-dessus. Sources externes `REFERENCE_ONLY` : aucune illustration ni ressource importée, aucun droit de production inféré. Revalider sur changement de source, de version, de périmètre LITD ou à la première preuve expérimentale. Conserver le témoin et consigner un résultat négatif s’il invalide le transfert.

- [Khronos, spécification glTF 2.0, matériaux](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#materials)
- [Godot 4.7, CanvasTexture et lumières 2D](https://docs.godotengine.org/en/4.7/classes/class_canvastexture.html)
- [Smithsonian, plat de laque sculptée S1987.395](https://collections.si.edu/search/detail/edanmdm%3Afsg_S1987.395)

[Synthèse de la rubrique](ETUDE_PARAMETRES_PBR_CONCEPTION.md) · [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md)
