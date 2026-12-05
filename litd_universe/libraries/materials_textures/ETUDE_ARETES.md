# MAT-02-10 : Arêtes

**Bibliothèque :** Matériaux et textures / Paramètres PBR/conception. **Date :** 3 décembre 2026. **Statut :** étude documentaire rédigée ; application `experimental`, non testée. **Utilité :** prioritaire. **Systèmes LITD :** Combat 2D et équipements modulaires. **Confiance :** élevée sur la distinction dans son domaine d’origine, moyenne sur le transfert ; effet et coût réels inconnus.

## Besoin LITD

Séparer contour externe, chanfrein et éraflure sur les pièces modulaires, sans entourer chaque module d’un filet brillant.

## État des preuves

Les microfacettes décrivent une réponse locale à la lumière ; le chanfrein correspond plutôt à une orientation de surface qui évolue entre faces. Une normale peinte ne modifie pas la silhouette du sprite. Un bord clair peut donc être un changement de normale, une couleur de substrat exposé ou un choix d’éclairage illustré ; les trois ne se remplacent pas.

## Comparaison, contre-exemples et limites

Les arêtes qui se frottent peuvent s’user mais une zone abritée ne prend pas automatiquement un liseré blanc. Sur un profil retourné, un reflet peint continu peut contredire la lumière ; à l’articulation un double filet dessine une fausse découpe. Normaliser l’observation des deux profils, pas une hauteur de liseré universelle.

## Épreuve proposée, non exécutée

Comparer arêtes sans liseré, liseré sélectif peint et relief local léger sur deux pièces qui se chevauchent. Mesurer la compréhension du recouvrement, la séparation sur deux fonds et les doubles bords dans la pose fermée. Écarter toute version qui ressemble à une surbrillance de sélection.

## Sources, droits et revalidation

Corpus borné au besoin ci-dessus. Sources externes `REFERENCE_ONLY` : aucune illustration ni ressource importée, aucun droit de production inféré. Revalider sur changement de source, de version, de périmètre LITD ou à la première preuve expérimentale. Conserver le témoin et consigner un résultat négatif s’il invalide le transfert.

- [Godot 4.7, CanvasTexture et lumières 2D](https://docs.godotengine.org/en/4.7/classes/class_canvastexture.html)
- [Institut canadien de conservation, forces physiques](https://www.canada.ca/en/conservation-institute/services/agents-deterioration/physical-forces.html)
- [Smithsonian, plat de laque sculptée S1987.395](https://collections.si.edu/search/detail/edanmdm%3Afsg_S1987.395)

[Synthèse de la rubrique](ETUDE_PARAMETRES_PBR_CONCEPTION.md) · [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md)
