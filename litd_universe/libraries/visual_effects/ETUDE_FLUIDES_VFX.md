# VFX-02 · Fluides

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire, aucune implémentation ni essai. **Utilité :** décors 2D et retour visuel du gameplay LITD. **Confiance :** élevée sur les références situées ; moyenne pour le transfert. Aucun choix de moteur/rendu ni décision ajoutée.

En 2D, séparer quatre informations lisibles : la surface responsable, le point de contact, le trajet et le reste éventuel. Le réalisme de chaque goutte compte moins que l’attribution de l’effet à la bonne source et au bon moment. La condensation n’est pas à produire.

| Besoin | Comparaison | Risque à exclure |
| --- | --- | --- |
| Surface (eau, boue, huile fictive) | Reflet fragmenté, contour mat, limite de pellicule | Ne pas déduire d’état de déplacement, de danger ou d’interaction élémentaire. |
| Contact (sang stylisé, éclaboussures, gouttes) | Accent de silhouette, lobe d’éjection ou simple point de contact | Un effet bref rend l’événement lisible ; il ne valide ni affliction, ni second impact. |
| Trajet (ruissellement) | Marque peinte ancrée à la paroi ou courte animation | Le trajet orienté par le relief ne devient ni route jouable ni météo dynamique. |
| État visible (bulles, mousse) | Points isolés contre motif collectif, en substrat ou en surface | Ne pas confondre émission locale, cible et fond d’eau. |
| Condensation | Référence documentaire exclusivement | Aucun effet, texture dédiée ou transformation partielle. |

**Épreuve proposée :** Comparer une image à plat, une animation localisée et une version sans effet sur une même interaction déjà validée. Relever attributions erronées, changements de règle perçus, perte de contour, recouvrement du HUD et temps d’image à résolution identique. Un shader de lecture d’écran ou des particules ne sont à retenir qu’après comparaison avec une animation dessinée.

## Études de détail (10/10)

- [VFX-02-01 · Eau](ETUDE_EAU_VFX02.md)
- [VFX-02-02 · boue](ETUDE_BOUE_VFX02.md)
- [VFX-02-03 · huile fictive](ETUDE_HUILE_FICTIVE_VFX02.md)
- [VFX-02-04 · sang stylisé](ETUDE_SANG_STYLISE_VFX02.md)
- [VFX-02-05 · éclaboussures](ETUDE_ECLABOUSSURES_VFX02.md)
- [VFX-02-06 · ruissellement](ETUDE_RUISSELLEMENT_VFX02.md)
- [VFX-02-07 · gouttes](ETUDE_GOUTTES_VFX02.md)
- [VFX-02-08 · condensation](ETUDE_CONDENSATION_REFERENCE_VFX02.md)
- [VFX-02-09 · bulles](ETUDE_BULLES_VFX02.md)
- [VFX-02-10 · mousse](ETUDE_MOUSSE_VFX02.md)

## Références de synthèse

- [USGS, tension superficielle de l’eau](https://www.usgs.gov/water-science-school/science/surface-tension-and-water)
- [Étude d’impact d’une goutte sur un film liquide (Physical Review Fluids 8, 053603)](https://journals.aps.org/prfluids/abstract/10.1103/PhysRevFluids.8.053603)
- [Godot, shaders de lecture d’écran](https://docs.godotengine.org/en/stable/tutorials/shaders/screen-reading_shaders.html)
- [Godot, shaders CanvasItem](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/canvas_item_shader.html)

Toutes les références sont `REFERENCE_ONLY`. Aucun essai conclu ni licence d’actif déduite. Revalider au premier essai ou sur évolution du projet, de la version moteur ou des conditions de la source. [Index](ENCYCLOPEDIC_INDEX_V2.md) · [Registre](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
