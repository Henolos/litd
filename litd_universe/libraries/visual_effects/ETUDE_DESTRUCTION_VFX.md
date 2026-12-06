# VFX-04 · Destruction

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire, aucune implémentation ni essai. **Utilité :** décors 2D et retour visuel du gameplay LITD. **Confiance :** élevée sur les références situées ; moyenne pour le transfert. Aucun choix de rendu ou décision ajoutée.

Étudier la lisibilité d’une matière quand le décor est représenté comme altéré. Ne pas confondre forme initiale, bord altéré, fragments et état final de la scène. Les observations matérielles servent à faire des silhouettes distinctes, pas à produire une méthode de rupture ni un système de destruction.

| Besoin | Comparaison | Risque à exclure |
| --- | --- | --- |
| Matériaux minéraux : pierre, verre, céramique | Distinguer volumes, reflets, chant opaque et bord | La couleur seule ne sépare pas les trois ; aucune résistance réelle déduite. |
| Terre, bois, textile, métal | Souplesse dessinée, orientation des bords et déformation visible | Une même poussière ou le même trait de fissure produit une identité générique. |
| Fissure, éclat, poussière | Séparer préexistant, contact, fragment et voile ; éviter la surcharge | Ne pas simuler un signal de danger ou un deuxième impact. |
| Débris et retombée | Animation dessinée, quelques silhouettes, émetteur plafonné ; comparer à aucun résidu | Un débris n’implique ni collision, ni ramassage, ni changement persistant. |

**Épreuve proposée :** Comparer trois rendus originaux sur un changement visuel existant : silhouette seule, quelques marques secondaires, puis version plus riche. À petite taille et avec effets réduits, relever attribution de matière, origine et fin, faux changement de collision et occlusion du HUD. Mesurer temps d’image sans modèle physique et supprimer la couche qui n’améliore pas la lecture. Ne pas reproduire de destruction réelle.

## Études de détail (12/12)

- [VFX-04-01 · Pierre](ETUDE_PIERRE_VFX04.md)
- [VFX-04-02 · terre](ETUDE_TERRE_VFX04.md)
- [VFX-04-03 · bois](ETUDE_BOIS_VFX04.md)
- [VFX-04-04 · métal](ETUDE_METAL_VFX04.md)
- [VFX-04-05 · verre](ETUDE_VERRE_VFX04.md)
- [VFX-04-06 · céramique](ETUDE_CERAMIQUE_VFX04.md)
- [VFX-04-07 · textile](ETUDE_TEXTILE_VFX04.md)
- [VFX-04-08 · fissure](ETUDE_FISSURE_VFX04.md)
- [VFX-04-09 · éclat](ETUDE_ECLAT_VFX04.md)
- [VFX-04-10 · poussière](ETUDE_POUSSIERE_CONTACT_VFX04.md)
- [VFX-04-11 · débris](ETUDE_DEBRIS_VFX04.md)
- [VFX-04-12 · retombée](ETUDE_RETOMBEE_VFX04.md)

## Références de synthèse

- [USGS, granite et formes d’altération](https://pubs.usgs.gov/of/2004/1007/granite.html)
- [USGS, étude du dépôt de l’éboulement d’Ahwiyah Point](https://pubs.usgs.gov/publication/70173719)
- [NIST, Fractography of Ceramics and Glasses](https://www.nist.gov/publications/nist-recommended-practice-guide-fractography-ceramics-and-glasses-4th-edition)
- [US Forest Service, Wood Handbook](https://research.fs.usda.gov/fpl/wood-handbook)
- [Institut canadien de conservation, soin des textiles et costumes](https://www.canada.ca/fr/institut-conservation/services/conservation-preventive/lignes-directrices-collections/textiles-costumes.html)
- [Godot, GPUParticles2D](https://docs.godotengine.org/en/stable/classes/class_gpuparticles2d.html)

Toutes les références sont `REFERENCE_ONLY`. Aucun essai conclu ni licence d’actif déduite. Revalider au premier essai ou sur évolution du projet, de la version moteur ou des conditions de la source. [Index](ENCYCLOPEDIC_INDEX_V2.md) · [Registre](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
