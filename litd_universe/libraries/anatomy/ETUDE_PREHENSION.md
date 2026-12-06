# Préhension humaine : rig 2D et objets fictifs

**Identifiant :** ANA-01-11 · **Rubrique :** Anatomie / Humain / préhension. **Date :** 3 décembre 2026. **Statut :** `experimental` pour la transposition. **Utilité :** prioritaire pour le rig et les attaches. **Confiance :** élevée sur la distinction biomécanique et les fichiers lus, moyenne sur le transfert à LITD.

## Question, méthode et périmètre

À l'échelle de combat, quelles poses simples rendent le contact entre une main et un objet fictif non offensif lisible pour deux morphologies et deux orientations ? Recherche du 3 décembre 2026 : « human grasp taxonomy », « hand preshaping Santello », « thumb opposition CT », « grasp task natural environment », Godot 4.7 `Marker2D`, `Sprite2D` et ordre de rendu ; lecture des études originales et des API, confrontation au banc versionné. Sont inclus la pince, l'enveloppement, l'anticipation, la latéralité, les occlusions et les attaches. Sont exclus force simulée, diagnostic, maniement réel, gestes offensifs et règles de combat.

## Résultats et contre-preuves

- La [distinction historique de Napier](https://doi.org/10.1302/0301-620X.38B4.902) entre opposition pouce-doigts et appui plus important contre la paume est utile comme modèle visuel, pas comme taxonomie exhaustive. [Feix et al.](https://www.eng.yale.edu/grablab/pubs/Feix_THMS2016.pdf) distinguent 33 types à une main, ramenés à 17 configurations plus générales sous une hypothèse qui néglige notamment forme et taille. Il n'en découle ni obligation de produire 33 poses ni validité d'une unique prise.
- [Santello et Soechting](https://journals.physiology.org/doi/abs/10.1152/jn.1998.79.3.1307) observent une adaptation de la posture pendant l'approche. [L'étude complémentaire de synergies](https://pmc.ncbi.nlm.nih.gov/articles/PMC6793309/) comporte des objets imaginés ; elle ne mesure donc pas la force sur un objet réellement tenu. Limiter le transfert à une ouverture puis fermeture lisibles.
- [Une étude tomodensitométrique de l'opposition du pouce](https://pubmed.ncbi.nlm.nih.gov/28888568/) montre des mouvements combinés, pas une charnière plane. Ne pas déduire une courbe d'animation des postures extrêmes de neuf volontaires. [L'observation de prises au travail](https://www.eng.yale.edu/grablab/pubs/Feix_TOH2014_2.pdf) relie le choix à l'objet et à la tâche dans un petit échantillon de métiers. [Johansson et Westling](https://pubmed.ncbi.nlm.nih.gov/6499981/) constituent une contre-preuve à l'idée que la silhouette seule révèle une force de prise plausible.
- Distinguer quatre paramètres : direction écran, main anatomique, pose dessinée et repère de l'objet. Ne pas déduire la seconde de la première.

## Contrôle du banc et options

Au SHA `92610b7`, le [script du banc #668](../../../scripts/tests/combatant_equipment_rig_preview.gd) parent le marqueur `anchor_weapon_hand` et le sprite de la pièce tenue au même os de main ; le sprite n'est pas enfant du marqueur. L'`offset` graphiquement ajusté varie par orientation. Réussir un test sur la position du marqueur ne démontre ni contact apparent, ni bon calque, ni main dominante. Le [manifeste](../../../art/candidates/litd1_equipment_rig/equipment_manifest.json) ne confirme que des candidats. L'[API Marker2D](https://docs.godotengine.org/en/4.7/classes/class_marker2d.html), le [retournement Sprite2D](https://docs.godotengine.org/en/4.7/classes/class_sprite2d.html#class-sprite2d-property-flip-h) et l'[ordre CanvasItem](https://docs.godotengine.org/en/4.7/classes/class_canvasitem.html#class-canvasitem-property-z-index) séparent position, texture et rendu.

Comparer le décalage graphique actuel, un repère de contact par main anatomique avec pose locale simple, et des poses dessinées distinctes pour les exceptions. L'animation détaillée des doigts serait plus coûteuse et n'a pas d'intérêt prouvé au cadrage courant. Réutiliser la [fiche rig 2D](../../../docs/research/LITD1_RIG_2D_MODULAIRE.md) et le banc, pas un système de production parallèle.

## Épreuve proposée, non exécutée

Deux morphologies × deux orientations × trois objets originaux neutres (jeton, lanterne, paquet) × quatre phases (approche, contact, tenue, relâchement) = 48 états repères par variante. Consigner build, SHA, cadrage et pose. Comparer les points de contact visibles, pas uniquement les marqueurs. Pendant la tenue, relever écart normalisé par la largeur projetée de la paume et maximum ; noter tout point masqué « non observable ». Un seuil exploratoire à calibrer sur témoin peut être `max(1 px, 5 % de la largeur projetée de la paume)`. Rejeter flottement, inversion d'asymétrie ou de main non prévue, fixation prématurée et mauvais ordre des calques. Contre-épreuves : repère volontairement décalé, calque incorrect, miroir complet de l'objet asymétrique. Mesurer aussi temps de préparation et retouches ; garder les poses locales si le partage n'apporte pas de gain sans dégrader la lecture.

**Droits :** `REFERENCE_ONLY`, aucune figure ou texture tierce reprise. **Revalidation :** moteur, proportions, découpage, texture, latéralité, échelle ou premier essai en scène réelle. Aucun résultat de jeu ou de production revendiqué.

[Retour à l’annexe de bibliothèque](LITD1_APPLICATIONS.md) · [Registre transversal](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
