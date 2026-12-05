# MAT-02 : Paramètres PBR/conception

**Date :** 3 décembre 2026. **Statut :** synthèse documentaire des 19 occurrences d’index ; transfert `experimental`. **Utilité :** prioritaire pour combattants 2D, pertinente pour décors. **Confiance :** élevée sur la distinction des signaux, moyenne sur la hiérarchie artistique proposée et non mesurée. **Cadre :** personnage 2D illustré, deux profils de combat et rig modulaire ; aucun changement de moteur, d’orientation ou de décision.

## Pourquoi séparer trois échelles

Un matériau convaincant en gros plan peut devenir illisible en jeu. La bonne question est le signal qui aide à comprendre ce qui est devant soi au bon moment. La spécification glTF décrit des variables de matériau 3D ; CanvasTexture ne transporte pas ce pipeline. Les exemples de conservation expliquent des causes souvent concurrentes et matérialisées à des échelles différentes. Les utiliser pour organiser les indices, pas pour reproduire des objets ni diagnostiquer une cause réelle à l’écran.

| Famille comparée | Signal utile | Cas d’échec et arbitrage à éprouver |
|---|---|---|
| Réponse à la lumière : sec/humide, rugosité, réflexion, translucidité | À distance, valeur et différence de zones ; en second, éclat ou effet local d’épaisseur. | L’humide peut assombrir le diffus tout en accentuant un reflet. Ni le canal roughness ni l’alpha n’expriment ce couple ; une transparence partout compromet le contour. |
| Structure : porosité, grain, échelle, arêtes, joints, fissures | À la pose et au zoom joués, différencier une séparation construite, une fracture et une microtexture orientée. | Le grain filtre ou scintille, une normale ne modifie pas le contour, une répétition transforme un mur en grille. Réserver les formes d’accès ou d’articulation aux indices les plus robustes. |
| Histoire : salissure, usure, dépôt, corrosion, brûlure, gel, moisissure, végétalisation | Regrouper les traces selon contact, trajet de la matière, exposition et substrat ; conserver une portion témoin. | Plusieurs causes ont une couleur proche ; l’emplacement et la structure sont plus probants. Ne pas induire une affliction, une surface praticable ou un danger non prévu. |

## Trois approches réellement distinctes

1. **Texture peinte seule.** Sert de témoin et garde intacte la silhouette. Coût d’intégration faible, mais un contraste directionnel peint peut rester fixe sous un changement de lumière.
2. **Texture peinte + normal et spéculaire locaux.** Candidat uniquement sur les reliefs qui gagnent à réagir. Comparer les profils et les chevauchements ; chaque carte ajoute une ressource à produire, aligner et contrôler. L’implémentation Compatibility n’est pas un convertisseur de matériau glTF.
3. **Réponse physique 3D ou simulation d’altération.** Utile comme explication ou, plus tard, dans un chantier 3D distinct. Non retenue comme première épreuve de combat : exposition des cartes ou changement d’outil ne garantit ni silhouette ni lisibilité, coûts non chiffrés. Pas de nouveau système météo/affliction.

**Synthèse pour LITD, non validée :** essayer d’abord une hiérarchie « découpes et valeurs, puis indices de matière, puis effet lumineux facultatif ». Avec motifs et costumes originaux compatibles avec l’identité sino-gothico-dark fantasy, la structure du vêtement donne la première lecture ; la patine ne remplace ni la silhouette, ni un code d’interface, ni un signe de faction.

## Épreuve commune proposée

Sur une pièce de cuir, un textile et une pièce laquée fictive, garder états, poses et cadrage identiques. Comparer A peint, B peint à relief local, C témoin simplifié ; déplacer la lumière et observer deux fonds, les deux profils, l’animation et la taille réelle. Faire identifier avant débrief matière et recouvrement ; noter faux états, rupture de raccord, scintillement et coût de production/temps d’image/mémoire une fois mesurables. Dans un décor témoin, proposer trois altérations de causes visuelles proches et demander d’identifier le passage sans les prendre pour des mécaniques. Si la variante enrichie ne bat pas le témoin sur la tâche visée ou introduit une confusion, ne pas la promouvoir. Aucune épreuve ni mesure exécutée.

## Dix-neuf études rattachées

- `MAT-02-01` : [Couleur sèche](ETUDE_COULEUR_SECHE.md).
- `MAT-02-02` : [Couleur humide](ETUDE_COULEUR_HUMIDE.md).
- `MAT-02-03` : [rugosité](ETUDE_RUGOSITE.md).
- `MAT-02-04` : [réflexion](ETUDE_REFLEXION.md).
- `MAT-02-05` : [Translucidité](ETUDE_TRANSLUCIDITE.md).
- `MAT-02-06` : [Porosité](ETUDE_POROSITE.md).
- `MAT-02-07` : [Grain](ETUDE_GRAIN.md).
- `MAT-02-08` : [Échelle du motif](ETUDE_ECHELLE_MOTIF.md).
- `MAT-02-09` : [Salissure](ETUDE_SALISSURE.md).
- `MAT-02-10` : [Arêtes](ETUDE_ARETES.md).
- `MAT-02-11` : [Joints](ETUDE_JOINTS.md).
- `MAT-02-12` : [Fissures](ETUDE_FISSURES.md).
- `MAT-02-13` : [Usure de contact](ETUDE_USURE_CONTACT.md).
- `MAT-02-14` : [Dépôt](ETUDE_DEPOT.md).
- `MAT-02-15` : [Corrosion](ETUDE_CORROSION.md).
- `MAT-02-16` : [Brûlure](ETUDE_BRULURE.md).
- `MAT-02-17` : [Gel](ETUDE_GEL.md).
- `MAT-02-18` : [Moisissure](ETUDE_MOISISSURE.md).
- `MAT-02-19` : [Végétalisation](ETUDE_VEGETALISATION.md).

## Sources, droits et revalidation

- [Khronos, spécification glTF 2.0, matériaux](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#materials)
- [Godot 4.7, CanvasTexture et lumières 2D](https://docs.godotengine.org/en/4.7/classes/class_canvastexture.html)
- [Godot 4.7, CanvasItem et filtrage](https://docs.godotengine.org/en/4.7/classes/class_canvasitem.html)
- [Pharr, Jakob et Humphreys, PBRT 4e éd., filtrage des textures](https://pbr-book.org/4ed/Textures_and_Materials/Texture_Sampling_and_Antialiasing)
- [Smithsonian, plat de laque sculptée S1987.395](https://collections.si.edu/search/detail/edanmdm%3Afsg_S1987.395)
- [Getty, Giorgio Torraca, Lectures on Materials, chap. 3](https://getty.edu/conservation/publications_resources/pdf_publications/pdf/torraca.pdf#page=96)
- [Institut canadien de conservation, textiles et costumes](https://www.canada.ca/en/conservation-institute/services/preventive-conservation/guidelines-collections/textiles-costumes.html)
- [Institut canadien de conservation, soin des objets en métal](https://www.canada.ca/en/conservation-institute/services/preventive-conservation/guidelines-collections/metal-objects.html)
- [Godot 4.7.2, shader Canvas Compatibility](https://github.com/godotengine/godot/blob/4.7.2-stable/drivers/gles3/shaders/canvas.glsl#L387-L402).

Sources externes `REFERENCE_ONLY` ; aucun actif repris. Réexaminer si version/cible de rendu, échelle des sprites, direction artistique ou signaux UI changent, et à la première preuve expérimentale. La clôture porte sur la rédaction des occurrences de la rubrique, pas sur leur validation dans le jeu.
