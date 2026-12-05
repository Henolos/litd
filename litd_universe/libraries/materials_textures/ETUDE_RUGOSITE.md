# Rugosité : métrologie, PBR et éclairage illustré 2D

**Identifiant :** MAT-02-03 · **Rubrique :** Matériaux et textures / Paramètres PBR et conception / rugosité. **Date :** 3 décembre 2026. **Statut :** `experimental`. **Utilité :** prioritaire pour le relief des combattants illustrés. **Confiance :** élevée sur les formats, code et notions physiques ; moyenne sur le transfert visuel, non testé.

## Question et méthode

Déterminer ce qui se transpose à des pièces d'équipement 2D sans confondre paramètre PBR et réglage Godot. Recherches du 3 décembre : « NIST surface roughness step height Ra Rq », « Khronos glTF metallic roughness microfacet linear G », « Godot 4.7 CanvasTexture specular shininess GLES3 » ; confrontation des normes, des guides et du code Godot 4.7.2, puis de la configuration versionnée LITD. Inclus : réponse des reflets, limites d'import, éclairage, QA visuel et coût local. Exclus : métrologie de laboratoire complète, matériau physique certifié, rendu obligatoire de production.

## Ce qui ne se convertit pas directement

| Notion | Fait vérifié | Limite pour LITD |
|---|---|---|
| Rugosité mesurée | Ra et Rq décrivent respectivement moyenne des écarts absolus et moyenne quadratique d'un profil, au sens décrit par le [NIST](https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources). Ils dépendent du protocole et de l'échelle. | Aucun de ces nombres n'est un réglage moteur. |
| Roughness PBR | La [spécification glTF](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#material-pbrmetallicroughness-metallicroughnesstexture) décrit le canal G linéaire et des valeurs de 0 à 1 ; son [modèle de microfacettes](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#microfacet-model) emploie `alpha = roughness²`. | Relation avec la forme du reflet, pas recette de conversion 2D. |
| Spéculaire illustré | L'[API CanvasTexture 4.7](https://docs.godotengine.org/en/4.7/classes/class_canvastexture.html) et le [tutoriel](https://docs.godotengine.org/en/4.7/tutorials/2d/2d_lights_and_shadows.html#normal-and-specular-maps) distinguent diffuse, normale, masque/teinte et exposant spéculaire sous lumière 2D. | Le contrôle n'émule pas le matériau glTF ; la normale encode une orientation, pas la rugosité. |

**Contre-preuves.** Le [NIST sur le brillant des revêtements](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=860584) relie rugosité RMS et brillant dans des conditions particulières, pas par conversion universelle. Dans [le shader Godot Compatibility 4.7.2](https://github.com/godotengine/godot/blob/4.7.2-stable/drivers/gles3/shaders/canvas.glsl#L387-L402), le lobe est de type Blinn ; [l'échantillonnage](https://github.com/godotengine/godot/blob/4.7.2-stable/drivers/gles3/shaders/canvas.glsl#L608-L621) et [l'encodage CPU](https://github.com/godotengine/godot/blob/4.7.2-stable/drivers/gles3/storage/texture_storage.cpp#L390-L397) séparent les canaux RGB (pondération et teinte) et l'alpha lié à l'exposant. Le libellé de documentation plus clair → plus brillant n'autorise ni l'import direct du canal glTF ni une règle `1 - roughness`. L'API décrit le défaut 1.0 comme neutralisant les reflets ; le traiter comme un témoin à vérifier, pas un plein effet présumé.

## Application et vérification proposées

La [configuration LITD](../../../project.godot) déclare Godot 4.7 et `gl_compatibility` ; le [banc d'équipement](../../../.github/workflows/equipment-rig-integrity.yml) lance un aperçu sans interface sous 4.7.2. Ce n'est pas une preuve visuelle ni de performance. Comparer diffus peint, diffus + normales, et diffus + normales + reflet local. Un reflet peint et un reflet dynamique peuvent se doubler ou masquer un indice du HUD. Aucun système parallèle requis.

1. Sur Compatibility 4.7.2 et une scène constante, comparer lumière coupée, normale ajoutée, trois RGB à alpha constant, trois alpha à RGB constant et réglage par défaut. Conserver même texture diffuse, trajectoire de lumière, exposition et cadrage. Mesurer pic, largeur apparente du lobe, pixels écrêtés ; confirmer la direction de l'effet, pas une conversion.
2. Sur les deux orientations du banc, fonds clair/sombre et vues à l'échelle du combat, comparer des pièces originales de textile, métal et laque. Refuser reflet doublé, point de brillance incohérent au retournement ou information tactique masquée ; comparer au témoin peint.
3. Isoler même résolution, nombre de sprites et lumières sur appareil indiqué. Comparer médiane et p95 des temps de rendu sur répétitions échauffées, avec et sans effet. Ne pas inventer de budget si la cible n'en a pas ; si la lecture ou la charge se dégrade, conserver le témoin.

**Essais :** non exécutés. **Droits :** `REFERENCE_ONLY`, aucune image ou carte tierce importée. **Revalidation :** moteur, profil de rendu, import, échelle des sprites, lumière ou scène de combat. Aucune valeur de production adoptée.

[Retour à l’annexe de bibliothèque](LITD1_APPLICATIONS.md) · [Registre transversal](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
