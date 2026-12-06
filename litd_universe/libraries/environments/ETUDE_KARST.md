# Karst : relief et exploration à nœuds

**Identifiant :** ENV-02-09 · **Rubrique :** Environnements / Relief / karst. **Date :** 3 décembre 2026. **Statut :** `experimental`. **Utilité :** pertinente pour cartes et biomes. **Confiance :** élevée sur les observations référencées, moyenne sur le transfert.

## Question, recherche et périmètre

Quels indices de karst rendent embranchements, retours et chemins cachés lisibles sans créer de nouvelle simulation ? Recherche du 3 décembre : « USGS karst aquifers recharge conduits », « UNESCO South China Karst Shilin Libo Wulong Guilin », « Mammoth Cave fossil passage levels », « lava tube formation NPS », « Grand Canyon river incision » ; comparaison de dossiers institutionnels, d'une étude de terrain et du [document maître](../../../docs/conception/LITD1_DOCUMENT_MAITRE.md). Limites : karst carbonaté, formes et circulation d'eau utiles au dessin de cartes à nœuds, non-inventaire mondial et aucune ingénierie ni exploration réelle proposée.

## Formes, contre-exemples et transfert

- D'après l'[USGS](https://www.usgs.gov/mission-areas/water-resources/science/karst-aquifers) et [Taylor et Greene](https://pubs.usgs.gov/tm/04d02/pdf/TM4-D2-chap3.pdf), la dissolution de roches solubles peut ouvrir certaines fractures. L'eau se partage entre matrice, fissures et conduits ; un conduit ne prouve pas une galerie humaine. Une doline n'implique pas systématiquement un effondrement unique, et une perte n'identifie pas son exutoire par simple lecture du couvert cartographique.
- Le [dossier UNESCO de Chine du Sud](https://whc.unesco.org/fr/list/1248/) distingue les aiguilles de Shilin, les reliefs groupés et pertes de Libo, les dépressions, ponts et grottes de Wulong, et des pics isolés ou groupés autour de Guilin. [Waltham](https://digitalcommons.usf.edu/kip_articles/4802/) apporte un contrepoint : ne pas réduire `fenglin` et `fengcong` à deux silhouettes ou à une séquence de formation universelle. [Huang et al., Maocun](https://www.cgsjournals.com/zgdzdcqkw-data/zgyr/2017/5/PDF/zgyr201705007.pdf) distinguent des tronçons dominés par conduits ou fissures ; les observations saisonnières ne sont pas des paramètres génériques.
- Aux États-Unis, le [NPS décrit Mammoth Cave](https://home.nps.gov/maca/learn/nature/how-mammoth-cave-formed.htm) avec des niveaux anciens au-dessus du système actif : distinguer accès sec et fond où passe l'eau. Un [tube de lave](https://www.nps.gov/labe/learn/nature/geology.htm) résulte d'un processus volcanique distinct. Une [gorge fluviale de surface](https://www.nps.gov/grca/learn/nature/grca-geology.htm) n'établit pas à elle seule une circulation souterraine.
- Comparer trois couches de lecture indépendantes : relief visible, accès du joueur et indice d'eau. Une perte peut signaler une direction non praticable ; une résurgence ne prouve pas un raccourci accessible ; une ouverture visible de l'intérieur n'est pas une issue.

## Maquette et épreuve proposées, non exécutées

Sept nœuds originaux : Entrée, Belvédère, Perte, Pont, Galerie sèche, Résurgence et Sortie. Parcours public Entrée → Belvédère → Pont → Sortie. Branche d'observation Belvédère → Perte. Après révélation par une condition existante, parcours facultatif Pont → Galerie sèche → Résurgence → Sortie, sans contourner le Pont. Le fil hydrologique fictif Perte → conduit non jouable → Résurgence ne crée aucune arête traversable. Ne pas toucher à TEM-02 ni ajouter hydrologie simulée, temps, crue ou déplacement 3D libre.

1. Contre-épreuves : perte sans exutoire visible, croisement d'eau sous le pont sans jonction, ciel visible sans issue, conduit actif dessiné distinct d'une galerie sèche. Exiger zéro passage inféré du trait d'eau, zéro arête sans nœud, aucune barrière contournée et une voie publique toujours praticable.
2. Test exploratoire : quatre lecteurs sur cinq retrouvent le chemin public et distinguent perte d'eau et entrée praticable sur une vue non légendée, puis comparer avec légende. Consigner même les confusions sur les essais réussis.
3. Comparer à une gorge témoin : si la variante karstique n'améliore pas la compréhension du détour ou du retour, conserver la mise en scène visuelle sans embranchement supplémentaire.

**Droits :** `REFERENCE_ONLY`, aucune carte, photographie ou géométrie de site réel importée. **Revalidation :** changement du contrat de cartes et des retours, premier test sur maquette ou nouvelle contre-preuve. Aucun lieu canonique ajouté.

[Retour à l’annexe de bibliothèque](LITD1_APPLICATIONS.md) · [Registre transversal](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
