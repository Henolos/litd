# VFX-03 · Énergie/nature

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire, aucune implémentation ni essai. **Utilité :** décors 2D et retour visuel du gameplay LITD. **Confiance :** élevée sur les références situées ; moyenne pour le transfert. Aucun choix de moteur/rendu ni décision ajoutée.

Ne pas coder toutes les sources lumineuses par le même halo ni faire de l’intensité une valeur de gameplay. Séparer émission, animation, diffusion, persistance et portée perçue. L’approche est graphique, originale et localisée dans les lieux ou actions existants ; aucun mécanisme physique, biologique ou d’affliction n’est introduit.

| Besoin | Comparaison | Risque à exclure |
| --- | --- | --- |
| Feu, braise, étincelle | Silhouette de foyer continue, point décroissant, accent bref | Confusion entre décor et danger ou entre étincelle et projectile. |
| Foudre et onde | Tracé local, front discontinu, lueur sans répétition rapide | Portée et rebonds perçus différents de ceux des règles déjà validées. |
| Lueurs persistantes | Point émis, reflet témoin ou trace qui s’éteint | Confusion entre luminosité et état actif ; aucune interprétation biologique. |
| Lumière volumétrique suggérée | Fond peint, masque 2D, éclairage local ; simulation non présumée | Faisceau traversant un obstacle, silhouettes lavées ou surcoût au rendu. |

**Épreuve proposée :** Comparer rendu minimal, rendu détaillé et effets réduits avec scène et événements identiques. Noter d’abord origine, frontière perçue et fin du signal, puis performance et lecture du HUD. Vérifier les superpositions et les passages successifs avant de parler de confort ; éviter les clignotements, conserver les signaux critiques sans dépendre de la couleur. Aucun test de conformité n’est revendiqué.

## Études de détail (8/8)

- [VFX-03-01 · Feu](ETUDE_FEU_VFX03.md)
- [VFX-03-02 · braise](ETUDE_BRAISE_VFX03.md)
- [VFX-03-03 · étincelle](ETUDE_ETINCELLE_VFX03.md)
- [VFX-03-04 · foudre](ETUDE_FOUDRE_VFX03.md)
- [VFX-03-05 · bioluminescence](ETUDE_BIOLUMINESCENCE_VFX03.md)
- [VFX-03-06 · phosphorescence](ETUDE_PHOSPHORESCENCE_VFX03.md)
- [VFX-03-07 · onde](ETUDE_ONDE_VFX03.md)
- [VFX-03-08 · lumière volumétrique](ETUDE_LUMIERE_VOLUMETRIQUE_VFX03.md)

## Références de synthèse

- [Microsoft, XAG 118 : photosensibilité](https://learn.microsoft.com/fr-fr/xbox/accessibility/xbox-accessibility-guidelines/118)
- [NASA, rayons crépusculaires et diffusion de la lumière](https://science.nasa.gov/earth/earth-observatory/crepuscular-rays-and-light-scattering-150090/)
- [Godot, lumières et ombres en 2D](https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html)
- [National Weather Service, différentes formes d’éclairs](https://www.weather.gov/safety/lightning-science-types-flashes)
- [NOAA Ocean Exploration, trois effets lumineux distincts](https://oceanexplorer.noaa.gov/edu/materials/3-light-effects-fact-sheet.pdf)

Toutes les références sont `REFERENCE_ONLY`. Aucun essai conclu ni licence d’actif déduite. Revalider au premier essai ou sur évolution du projet, de la version moteur ou des conditions de la source. [Index](ENCYCLOPEDIC_INDEX_V2.md) · [Registre](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
