# mCASTING : guide de l'utilisateur

*Version 2.10.0. Version illustrée : [mCASTING-guide-FR-EN.pdf](pdf/mCASTING-guide-FR-EN.pdf).*

mCASTING sert à choisir à l'oreille une voix IA pour chaque personnage d'un jeu, d'une vidéo ou d'une voix off. Les voix se fabriquent sur votre Mac.

## Installer

Il faut un Mac à puce Apple (M1 ou plus récent) sous macOS 15 ou plus récent. Les trois modèles indispensables pèsent environ 9 Go, la bibliothèque environ 40 Mo pour deux langues.

1. Téléchargez la dernière version sur `github.com/starbudweiser/mCASTING/releases`.
2. Décompressez et placez `mCASTING.app` dans Applications.
3. Ouvrez l'appli. Au premier besoin, elle installe son moteur (Python isolé et mlx-audio) dans son dossier de données.

L'interface suit la langue du Mac : français, anglais, espagnol ou italien.

## Premiers pas

Le guide s'ouvre au premier lancement et à chaque nouveau projet ; on le retrouve dans le menu de l'icône. « Plus tard » le ferme.

| Étape | Ce que vous faites |
|---|---|
| Projet | Nom, dossier de `casting.json`, une ou deux langues |
| Préparation | Choisir l'IA qui prépare le projet, ou aucune |
| Dialogues | Déposer un projet JSON, un CSV ou un texte « NOM : réplique » |
| Voix | Ce Mac, un autre ordinateur du réseau ou ElevenLabs |
| Écoute | Comparer les modèles cochés sur vos répliques (voix sur ce Mac) |
| Créatures | Seulement si des personnages ne sont pas humains |
| Bibliothèque | Lancer la fabrication des voix |

Une visite guidée de dix étapes se relance depuis le menu Aide ou les Réglages.

## Caster

1. Choisissez un personnage à gauche.
2. Filtrez les voix (genre, âge, ton, langue, favoris, clonées) ou cherchez un mot.
3. Écoutez avec ▶. Au survol : autre langue ou texte libre, réplique du personnage, comparaison A / B.
4. Cliquez sur « Choisir ».
5. Quand tout est casté, cliquez sur « Écrire casting.json » (le dossier du projet doit être choisi).

« Fidèle » garde le timbre exact de l'extrait. « Expressive » applique l'interprétation choisie, avec un timbre approché. Pour plusieurs personnages, sélectionnez avec ⌘ ou ⇧ puis « Assigner au hasard ».

La **fiche du personnage** permet de modifier nom, rôle, notes et répliques, et d'essayer chaque réplique.

Les **créatures et animaux** ont des voix suggérées, des effets et un cri sans paroles (modèle Stable Audio 3, 3,5 Go).

## Les voix

- **Bibliothèque** : 600 voix (150 hommes, 150 femmes, 60 enfants, 120 animaux, 120 créatures), avec un extrait dans les langues de vos projets.
- **Langues** : une ou deux par projet parmi 10 (français, anglais, allemand, espagnol, italien, portugais, russe, chinois, japonais, coréen). D'autres langues s'écoutent si un modèle installé les parle, avec parfois un léger accent.
- **Cloner** : fichier audio ou vidéo, ou lien web ; extrait de 15 à 25 s d'une seule voix ; transcription à vérifier ; case de consentement obligatoire. N'utilisez que des voix dont vous avez le droit.
- **Voix clonées** : filtres, regroupement et fiche modifiable (nom, personnage, personne clonée, comédien de doublage, source, genre, étiquettes), « Remplacer le fichier… ». La suppression efface l'extrait et retire la voix aux personnages.
- **Cache** : l'écran de génération permet de vider les écoutes et les essais. La bibliothèque, les voix clonées et le casting restent.

## Répliques

mTALKIE ou tout autre outil peut déposer des répliques dans la boîte de réception (format : [INBOX.md](INBOX.md)). Cherchez, filtrez, écoutez, puis attribuez à un personnage en mode « Inspiration » (réécrite) ou « Texte d'origine » (essais privés). « Exporter… » écrit les répliques affichées en CSV ou en JSON.

## Projets et agents

La page Projets montre une carte par projet. Retirer un projet ne touche ni son dossier ni son `casting.json`.

À l'étape Préparation, « Installer dans mes IA » ajoute le skill et le serveur MCP à Claude Code, Codex, Cursor ou Claude Desktop, après confirmation et avec sauvegarde des réglages. La commande se copie aussi depuis les Réglages. Demandez ensuite : « Importe ce projet dans mCASTING. » Format d'import : [IMPORT.md](IMPORT.md).

## Réglages et confidentialité

Réglages : icône (Dock, barre de menus ou les deux), visite guidée, dossier de la bibliothèque, dossier des modèles IA, mises à jour (vérification quotidienne), serveur MCP.

Vos projets et vos voix sont dans `~/Library/Application Support/mCASTING/`. Internet sert aux téléchargements, aux mises à jour, aux liens web à cloner et, si vous les choisissez, au serveur de voix ou à ElevenLabs. Les clés sont dans le Trousseau.

## En cas de problème

- **Génération lente** : un seul calcul à la fois, et le premier essai charge le modèle.
- **Modèle absent du guide** : il demande trop de mémoire ; l'écran Modèles TTS les liste tous.
- **Accent** : ajoutez la langue au projet pour obtenir un extrait natif.
- **Bouton « Écrire casting.json » grisé** : choisissez le dossier du projet.
- **L'agent ne voit pas mCASTING** : réinstallez le serveur puis relancez l'agent.

Licence MIT. Starbudweiser et Claude Code (Anthropic).
