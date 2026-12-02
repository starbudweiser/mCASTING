"""mCASTING, document « Interface » (FR | EN)."""
from socle_pdf import *

d = Doc("interface", ("Interface graphique", "User interface"), "cover-interface.jpg")
d.cover(("Le design Flat Mat de l'appli, ses couleurs, ses composants et chacun de ses écrans, en mode sombre, à jour de la 2.7.3.",
         "The app's Flat Mat design, its colors, its components and each of its screens, in dark mode, up to date with 2.7.3."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Le design", "The design"),
         ("Des surfaces mates et plates, deux thèmes, quelques couleurs de Socle et une règle : la sélection est toujours le plus contrasté.",
          "Matte, flat surfaces, two themes, a few Socle colors and one rule: the selection is always the most contrasted element."),
         "ui-1.jpg", ("Design", "Design"))

d.add(title(("Principes", "Principles"), ("Flat Mat", "Flat Mat")) +
      text(["mCASTING suit le design Flat Mat du DESKTOP MAC TOOLKIT : surfaces mates et plates, sans ombre ni dégradé. La hiérarchie vient des aplats, des filets d'un pixel et de la typographie."],
           ["mCASTING follows the DESKTOP MAC TOOLKIT's Flat Mat design: matte, flat surfaces with no shadow or gradient. Hierarchy comes from flat areas, one-pixel rules and typography."]) +
      cards([("Mat et plat", "Cartes en aplat, filet de 1 px, rayon 12 (cartes) et 8 (boutons, champs). Aucun flou.", "Matte and flat", "Flat cards, 1 px rule, radius 12 (cards) and 8 (buttons, fields). No blur."),
             ("Deux thèmes de Socle", "Sombre commun (#131316) et clair sable (#ece3d0), selon le système.", "Two Socle themes", "Common dark (#131316) and sand light (#ece3d0), following the system."),
             ("Le « m » orange", "Dans l'interface, le « m » minuscule du nom prend l'orange du logo, sauf dans un menu déroulant.", "The orange “m”", "In the interface, the name's lowercase “m” takes the logo's orange, except in a drop-down menu."),
             ("L'interface dit vrai", "États réels (serveur MCP prêt, calcul en cours), durées mesurées, coûts chiffrés avant toute dépense.", "The interface tells the truth", "Real states (MCP server ready, computation running), measured durations, costs priced before any spending."),
             ("Une sélection, un contraste", "L'élément choisi est le plus contrasté de son groupe : puce pleine, carte teintée.", "One selection, one contrast", "The chosen item is the most contrasted of its group: solid chip, tinted card."),
             ("Filigrane discret", "Le micro de l'icône, très grand et à peine visible, au fond du contenu.", "A quiet watermark", "The icon's microphone, very large and barely visible, behind the content.")]) +
      note(("En clair, les barres et la colonne de navigation passent en surface claire (#f7f1e3). Toutes les captures de ce document sont en sombre.",
            "In the light theme, the bars and the navigation column use the light surface (#f7f1e3). Every screenshot in this document is dark.")),
      ("Design", "Design"))

d.add(title(("Couleurs", "Colors"), ("Les couleurs de base", "The base colors")) +
      text(["Chaque couleur a une valeur pour le clair sable et une pour le sombre (<code>Flat.dyn</code>). Aucune teinte brune dans le sombre."],
           ["Each color has one value for the sand light theme and one for the dark theme (<code>Flat.dyn</code>). No brown tint in the dark theme."]) +
      table((["Rôle", "Clair sable · sombre"], ["Role", "Sand light · dark"]),
            [(["Fond", "#ece3d0 · #131316"], ["Background", "#ece3d0 · #131316"]),
             (["Barres et colonne", "#f7f1e3 · #131316"], ["Bars and column", "#f7f1e3 · #131316"]),
             (["Carte", "#f7f1e3 · #232327"], ["Card", "#f7f1e3 · #232327"]),
             (["Contrôle", "#e1d6bd · #2c2c31"], ["Control", "#e1d6bd · #2c2c31"]),
             (["Filet", "#d6c9ab · #303035"], ["Rule", "#d6c9ab · #303035"]),
             (["Texte", "#2b2619 · #e4e4e8"], ["Text", "#2b2619 · #e4e4e8"]),
             (["Texte secondaire", "#5c533d · #98989f"], ["Secondary text", "#5c533d · #98989f"]),
             (["Texte tertiaire", "#6e644d · #6c6c73"], ["Tertiary text", "#6e644d · #6c6c73"]),
             (["Accent (sélection)", "#0369a1 · #0a84ff"], ["Accent (selection)", "#0369a1 · #0a84ff"]),
             (["Marque (« m »)", "#d9622b · #f08a52"], ["Brand (“m”)", "#d9622b · #f08a52"]),
             (["Succès", "#276038 · #30d158"], ["Success", "#276038 · #30d158"]),
             (["Attention", "#764b06 · #ff9f0a"], ["Warning", "#764b06 · #ff9f0a"]),
             (["Création (vert des boutons)", "#276038 · #2f7d52"], ["Creation (button green)", "#276038 · #2f7d52"]),
             (["Avatar", "#2b2619 · #2c2c31"], ["Avatar", "#2b2619 · #2c2c31"])]),
      ("Design", "Design"))

d.add(title(("Couleurs", "Colors"), ("Panneaux colorés et ton sur ton", "Colored panels and tone on tone")) +
      text(["Les panneaux du Casting et de la fiche ont un fond propre : une teinte sombre en sombre, un sable plus ou moins appuyé en clair."],
           ["The Casting and sheet panels have their own background: a dark tint in dark mode, a lighter or deeper sand in light mode."]) +
      table((["Panneau", "Clair · sombre"], ["Panel", "Light · dark"]),
            [(["Bandeau du personnage, identité (bleu)", "#d3c5a4 · #1d3350"], ["Character strip, identity (blue)", "#d3c5a4 · #1d3350"]),
             (["Voix actuelle (vert)", "#e1d6bd · #1c3f2d"], ["Current voice (green)", "#e1d6bd · #1c3f2d"]),
             (["Répliques d'exemple (violet)", "#e1d6bd · #36285a"], ["Sample lines (violet)", "#e1d6bd · #36285a"]),
             (["Interprétation (jaune)", "#d3c5a4 · #423a1c"], ["Delivery (yellow)", "#d3c5a4 · #423a1c"]),
             (["Répliques attribuées (pêche)", "#fbe7dc · #45301f"], ["Assigned lines (peach)", "#fbe7dc · #45301f"])]) +
      h3(("Règle « ton sur ton »", "Tone-on-tone rule")) +
      text(["Sur un panneau coloré, les éléments prennent la teinte du panneau, éclaircie ou creusée. Seule la sélection est très contrastée."],
           ["On a colored panel, elements take the panel's tint, lightened or deepened. Only the selection is strongly contrasted."]) +
      table((["Élément", "Thème clair", "Thème sombre"], ["Element", "Light theme", "Dark theme"]),
            [(["Puce au repos", "blanc cassé 65 %", "blanc 9 %"], ["Resting chip", "off-white 65%", "white 9%"]),
             (["Texte des puces", "#2b2619", "blanc 88 %"], ["Chip text", "#2b2619", "white 88%"]),
             (["Sélection (puce active)", "accent, texte blanc", "blanc 94 %, texte #15151a"], ["Selection (active chip)", "accent, white text", "white 94%, text #15151a"]),
             (["Champ de saisie", "blanc cassé 75 %", "noir 22 %"], ["Input field", "off-white 75%", "black 22%"]),
             (["Description, en-têtes", "encre 66 %, 55 %", "blanc 68 %, 55 %"], ["Description, headers", "ink 66%, 55%", "white 68%, 55%"]),
             (["Avatar", "noir 72 %", "noir 28 %"], ["Avatar", "black 72%", "black 28%"])]),
      ("Design", "Design"))

d.add(title(("Typographie", "Typography"), ("Tailles et mesures", "Sizes and measures")) +
      text(["Police du système (SF Pro), aucune police embarquée. Les tailles sont fixes et identiques d'un écran à l'autre."],
           ["System font (SF Pro), no embedded font. Sizes are fixed and identical from one screen to the next."]) +
      table((["Usage", "Taille", "Détail"], ["Use", "Size", "Detail"]),
            [(["Titre de page", "16 pt semi-gras", "« Projets », nom du projet"], ["Page title", "16 pt semibold", "“Projects”, project name"]),
             (["Question du guide", "24 pt gras", "Une par écran"], ["Guide question", "24 pt bold", "One per screen"]),
             (["Nom d'un personnage ou d'une voix", "13 à 15 pt semi-gras", "Une ligne, infobulle si tronqué"], ["Character or voice name", "13 to 15 pt semibold", "One line, tooltip if truncated"]),
             (["Texte courant", "12 à 13 pt", "Descriptions, rôles, aides"], ["Body text", "12 to 13 pt", "Descriptions, roles, help"]),
             (["En-tête de section", "11 pt semi-gras", "Capitales, interlettrage 0,44"], ["Section header", "11 pt semibold", "Capitals, 0.44 spacing"]),
             (["Puce, étiquette", "11,5 et 11 pt", "Capsule, teinte d'état"], ["Chip, tag", "11.5 and 11 pt", "Capsule, state tint"]),
             (["Nom de l'appli (splash)", "40 pt, 800", "Commun à toutes les applis du kit"], ["App name (splash)", "40 pt, 800", "Shared by every app in the kit"])]) +
      h3(("Mesures", "Measures")) +
      bullets([("Rayons : 12 (cartes), 8 (boutons, champs), capsule (puces, étiquettes).", "Radii: 12 (cards), 8 (buttons, fields), capsule (chips, tags)."),
               ("Marges intérieures des cartes : 11 à 14 px ; entre cartes : 10 à 12 px.", "Card padding: 11 to 14 px; between cards: 10 to 12 px."),
               ("Fenêtre : 1200 × 740 au premier lancement, minimum 1000 × 640.", "Window: 1200 × 740 on first launch, minimum 1000 × 640."),
               ("Barre latérale : 212 px ; colonne des personnages : 280 px.", "Sidebar: 212 px; character column: 280 px.")]),
      ("Design", "Design"))

d.add(title(("Composants", "Components"), ("Boutons, puces, tuiles", "Buttons, chips, tiles")) +
      table((["Composant", "Description"], ["Component", "Description"]),
            [(["Bouton", "Fond contrôle, rayon 8. Survol : légère transparence ; appui : 98 %."], ["Button", "Control background, radius 8. Hover: slight transparency; press: 98%."]),
             (["Bouton principal", "Fond accent. Une seule action principale par zone."], ["Primary button", "Accent background. One primary action per area."]),
             (["Bouton de création", "Vert doux, texte blanc : « Nouveau projet »."], ["Create button", "Soft green, white text: “New project”."]),
             (["Puce, étiquette", "Capsule ; active = aplat d'accent. Pastille d'état : « 5 castés » (vert), « 2 à caster » (orange)."], ["Chip, tag", "Capsule; active = accent fill. State pill: “5 cast” (green), “2 to cast” (orange)."]),
             (["Tuile", "Ligne de liste ; sélection = teinte d'accent, sans contour."], ["Tile", "List row; selection = accent tint, no outline."]),
             (["Onde et lecture", "Barres de 2,5 px sur toute la largeur ; rond de lecture de 26 px."], ["Waveform and play", "2.5 px bars across the width; 26 px play circle."]),
             (["Avatar", "Carré arrondi avec l'initiale du personnage, texte blanc gras."], ["Avatar", "Rounded square with the character's initial, bold white text."]),
             (["Carte de choix (guide)", "Bouton radio, titre, aide ; la carte choisie a un contour d'accent et révèle ses options."], ["Choice card (guide)", "Radio button, title, help; the chosen card has an accent outline and reveals its options."])]) +
      note(("Règle d'accessibilité : un bouton n'est jamais placé à l'intérieur d'une carte elle-même cliquable. Les actions secondaires sont posées à côté, pour que VoiceOver atteigne chacune.",
            "Accessibility rule: a button is never placed inside a card that is itself clickable. Secondary actions sit next to it, so VoiceOver reaches each one.")),
      ("Design", "Design"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("La fenêtre et les projets", "The window and projects"),
         ("Une barre du haut, une colonne de navigation et une page de contenu posée sur le filigrane du micro.",
          "A top bar, a navigation column and a content page set on the microphone watermark."),
         "ui-2.jpg", ("Fenêtre", "Window"), right=True)

d.add(title(("Structure", "Structure"), ("Les zones de la fenêtre", "The window zones")) +
      shot_marked("bibliotheque", [(45, 2.6), (6.6, 50), (70, 8.1), (65, 12.7), (34.9, 22), (96, 20.6), (85, 8.1)],
            [("Barre du haut : nom avec son « m » orange, état du calcul (clic pour le détail), du serveur MCP et du moteur, Réglages.", "Top bar: name with its orange “m”, state of the computation (click for details), of the MCP server and of the engine, Settings."),
             ("Navigation : Projets, Casting, Bibliothèque, Voix clonées, Cloner, Répliques, Modèles TTS, puis les langues du projet.", "Navigation: Projects, Casting, Voice library, Cloned voices, Clone, Lines, TTS models, then the project languages."),
             ("Titre de page, compteur et recherche.", "Page title, counter and search."),
             ("Filtres.", "Filters."),
             ("Contenu : ici la grille des voix.", "Content: here the voice grid."),
             ("Fiche de l'élément sélectionné.", "Record of the selected item."),
             ("Actions de la page, à droite.", "Page actions, on the right.")]) +
      text(["L'icône vit dans le Dock, la barre de menus ou les deux (Réglages) ; un micro orange ouvre un menu sous l'icône."],
           ["The icon lives in the Dock, the menu bar or both (Settings); an orange microphone opens a menu under the icon."]),
      ("Fenêtre", "Window"))

d.add(title(("Lancement", "Launch"), ("Splash et ouverture", "Splash and opening")) +
      text(["Un splash sombre de 476 × 166 px, dans une fenêtre sans cadre de 500 × 190 px, s'affiche centré sur l'écran. L'icône arrive en tourbillon, les lettres du nom se retournent une à une, un filet orange se trace et le sous-titre « Casting de voix IA » apparaît, avec la version en bas à droite. « Réduire les animations » le rend fixe.",
            "La fenêtre principale s'ouvre centrée sur l'écran du pointeur, à la dernière taille choisie. Au premier lancement, la visite guidée démarre."],
           ["A dark 476 × 166 px splash, in a borderless 500 × 190 px window, appears centered on the screen. The icon swirls in, the letters of the name flip one by one, an orange rule is drawn and the subtitle “AI voice casting” appears, with the version at the bottom right. “Reduce motion” makes it still.",
            "The main window opens centered on the pointer's screen, at the last size chosen. On first launch, the guided tour starts."]) +
      table((["Instant", "Événement"], ["Time", "Event"]),
            [(["0 s", "Splash visible ; l'animation démarre au premier affichage."], ["0 s", "Splash visible; the animation starts at first display."]),
             (["2 s", "Ouverture de la fenêtre principale, ou dès qu'elle est prête."], ["2 s", "Main window opens, or as soon as it is ready."]),
             (["3 s", "Début de la sortie : zoom arrière et fondu de 600 ms."], ["3 s", "Start of the exit: zoom out and a 600 ms fade."]),
             (["≈ 3,6 s", "Splash fermé."], ["≈ 3.6 s", "Splash closed."])]),
      ("Fenêtre", "Window"))

d.add(title(("Projets", "Projects"), ("Un projet par jeu ou par vidéo", "One project per game or video")) +
      shot("projets", ("La page Projets : trois cartes et la carte « Nouveau projet ».", "The Projects page: three cards and the “New project” card.")) +
      text(["Une carte par projet : langues, personnages et personnages castés, avancement, fichier <code>casting.json</code> et état. Un clic ouvre le projet dans Casting. La corbeille le retire de mCASTING après confirmation, sans toucher à son dossier. Filtre, « Importer un projet… » et « Nouveau projet » sont en haut ; la dernière carte rappelle qu'un agent peut aussi créer un projet par MCP."],
           ["One card per project: languages, characters and cast characters, progress, <code>casting.json</code> file and state. A click opens the project in Casting. The trash can removes it from mCASTING after confirmation, without touching its folder. Filter, “Import a project…” and “New project” sit at the top; the last card reminds you an agent can also create a project through MCP."]),
      ("Fenêtre", "Window"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Le casting", "Casting"),
         ("Choisir un personnage, écouter des voix, en retenir une, puis écrire casting.json.",
          "Pick a character, listen to voices, keep one, then write casting.json."),
         "ui-3.jpg", ("Casting", "Casting"))

d.add(title(("Casting", "Casting"), ("Choisir une voix", "Pick a voice")) +
      shot_marked("casting", [(14.0, 24), (29, 9.4), (42, 9.4), (60, 14.0), (97.2, 14.0), (32.0, 26.7), (98.8, 26.7), (65.7, 39.3), (93, 5.4)],
            [("Personnages : voix choisie en vert, « sans voix » en orange. Clic droit ou sélection multiple : voix aléatoires.", "Characters: chosen voice in green, “no voice” in orange. Right-click or multiple selection: random voices."),
             ("« Sans voix » ne garde que les personnages qui en attendent encore une.", "“No voice” keeps only the characters still waiting for one."),
             ("Les deux onglets : choisir une voix, fiche du personnage.", "The two tabs: pick a voice, character sheet."),
             ("Interprétation : neutre, fatigué, joyeux, colère, ou une consigne libre.", "Delivery: neutral, tired, joyful, angry, or a free direction."),
             ("Fidèle garde le timbre exact ; Expressive joue l'émotion avec un timbre approché.", "Faithful keeps the exact timbre; Expressive plays the emotion with an approximate timbre."),
             ("Recherche et filtres : genre, âge, ton, langue, favoris, clonées.", "Search and filters: gender, age, tone, language, favorites, cloned."),
             ("Commutateur liste ou cartes.", "List or cards switch."),
             ("Cartes de voix par genre ; les outils apparaissent au survol.", "Voice cards by gender; tools appear on hover."),
             ("Écrire casting.json dépose le casting dans le dossier du projet.", "Write casting.json puts the casting in the project folder.")]),
      ("Casting", "Casting"))

d.add(title(("Casting", "Casting"), ("Écouter, comparer, choisir", "Listen, compare, choose")) +
      text(["Sur chaque carte de voix, ▶ écoute l'extrait dans la langue écoutée. Au survol apparaissent le menu de langue (<b>FR ▾</b>), <b>Réplique du perso</b>, <b>Comparer</b> et <b>Choisir</b>. L'étoile met la voix en favori."],
           ["On each voice card, ▶ plays the sample in the listening language. On hover appear the language menu (<b>FR ▾</b>), <b>Character line</b>, <b>Compare</b> and <b>Choose</b>. The star marks the voice as a favorite."]) +
      bullets([("<b>Réplique du perso</b> fait dire par cette voix l'une de trois répliques du personnage, ou un texte libre, avec son jeu.", "<b>Character line</b> has this voice say one of the character's three lines, or a free text, with its delivery."),
               ("<b>Comparer</b> lance une écoute A/B avec la voix actuelle.", "<b>Compare</b> starts an A/B listening against the current voice."),
               ("<b>Choisir</b> attribue la voix au personnage. La voix choisie est teintée en vert.", "<b>Choose</b> assigns the voice to the character. The chosen voice is tinted green."),
               ("Le menu de langue liste d'abord les langues du projet (extrait prêt), puis toutes les autres langues que sait dire un modèle installé, avec le même timbre. Une mention rappelle l'accent possible. <i>Texte libre…</i> fait dire la phrase de votre choix.", "The language menu lists the project's languages first (sample ready), then every other language an installed model can speak, with the same timbre. A note reminds you of the possible accent. <i>Free text…</i> has the voice say the sentence of your choice.")]) +
      h3(("Dossier et fichier de casting", "Folder and casting file")) +
      text(["Le bouton <b>Dossier</b> porte le nom du dossier du projet et s'affiche en orange si ce dossier a disparu. mCASTING retient un dossier par projet : les fenêtres Ouvrir et Enregistrer partent du dernier dossier utilisé dans le projet affiché. <b>Écrire casting.json</b> dépose le fichier dans le dossier du projet ; sans dossier, le bouton est désactivé."],
           ["The <b>Folder</b> button carries the project folder's name and turns orange if that folder has disappeared. mCASTING remembers one folder per project: the Open and Save windows start from the last folder used in the project on display. <b>Write casting.json</b> puts the file in the project folder; with no folder, the button is disabled."]) +
      note(("Dans la liste des voix comme sur les cartes, la sélection est une teinte, sans contour. Les cartes ne redessinent que ce qui change, pour que les sélections restent vives.",
            "In the voice list as on the cards, the selection is a tint, with no outline. Cards redraw only what changes, so selections stay quick.")),
      ("Casting", "Casting"))

d.add(title(("Fiche du personnage", "Character sheet"), ("Tout sur un personnage, sans rien tronquer", "Everything about a character, nothing truncated")) +
      shot("fiche", ("La fiche du personnage : identité, interprétation, répliques d'exemple et répliques attribuées.", "The character sheet: identity, delivery, sample lines and assigned lines.")) +
      text(["Deux colonnes. À gauche, l'identité (nom, rôle et description, notes), la voix actuelle du projet source avec ses extraits quand il y en a une, et l'interprétation par défaut. À droite, les répliques d'exemple, chacune avec « Essayer la réplique » et une liste modifiable, puis les répliques attribuées depuis la base de répliques. Pour une créature ou un animal, les effets de voix et le cri s'ajoutent."],
           ["Two columns. On the left, identity (name, role and description, notes), the source project's current voice with its samples when there is one, and the default delivery. On the right, the sample lines, each with “Try the line” and an editable list, then the lines assigned from the line database. For a creature or an animal, voice effects and the cry are added."]),
      ("Casting", "Casting"))

d.add(title(("Langues", "Languages"), ("Une ou deux langues par projet", "One or two languages per project")) +
      shot("langues-projet", ("La fenêtre « Langues du projet » : principale et secondaire, avec l'état de la bibliothèque.", "The “Project languages” window: main and secondary, with the library state."), width="96mm") +
      text(["Chaque projet a une langue <b>principale</b>, celle des répliques et du casting, et une <b>secondaire</b> facultative, choisies parmi les 10 langues du créateur de voix. Chacune s'écrit dans sa propre écriture. Le bouton <b>＋</b> de la barre latérale rouvre cette fenêtre à tout moment. Avant d'appliquer, elle indique ce qui est prêt et ce qui reste à calculer. Les répliques déjà saisies restent attachées à leur langue d'origine.",
            "Dans la barre latérale, un clic sur FR ou EN change la <b>langue écoutée</b> : les cartes de voix, le filtre Langue et les répliques de la fiche passent dans cette langue. Le badge d'une voix est orange quand une langue du projet lui manque encore."],
           ["Each project has a <b>main</b> language, the one of the lines and of the casting, and an optional <b>secondary</b> one, chosen among the 10 languages of the voice creator. Each is written in its own script. The sidebar's <b>＋</b> button reopens this window at any time. Before you apply, it shows what is ready and what remains to compute. Lines already typed stay attached to their original language.",
            "In the sidebar, a click on FR or EN changes the <b>listening language</b>: voice cards, the Language filter and the sheet's lines switch to that language. A voice's badge turns orange when a project language is still missing for it."]),
      ("Casting", "Casting"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Les bibliothèques", "The libraries"),
         ("600 voix prêtes, vos voix clonées, les répliques reçues d'autres outils, et le clonage lui-même.",
          "600 ready voices, your cloned voices, lines received from other tools, and cloning itself."),
         "ui-4.jpg", ("Bibliothèques", "Libraries"), right=True)

d.add(title(("Bibliothèque de voix", "Voice library"), ("600 recettes, un extrait par langue", "600 recipes, one sample per language")) +
      shot("bibliotheque", ("La bibliothèque : grille de voix et fiche de la voix sélectionnée.", "The library: voice grid and the selected voice's record.")) +
      text(["Le compteur « 600 recettes · 1 200 échantillons » donne l'état de la bibliothèque. La recherche libre accepte « bourru », « dragon », « enfant »… Les filtres couvrent le genre, la langue, les favoris, les clonées, les voix utilisées ou jamais utilisées. La fiche à droite affiche la recette, le moteur, les extraits disponibles, les projets qui utilisent la voix, et permet un essai sur une phrase libre avec une émotion."],
           ["The “600 recipes · 1,200 samples” counter gives the library's state. Free search accepts “gruff”, “dragon”, “child”… Filters cover gender, language, favorites, cloned, used or never-used voices. The record on the right shows the recipe, the engine, the available samples, the projects using the voice, and allows a test on a free sentence with an emotion."]),
      ("Bibliothèques", "Libraries"))

d.add(title(("Bibliothèque de voix", "Voice library"), ("Génération et langues de la bibliothèque", "Library generation and languages")) +
      shot("generation", ("Génération de la bibliothèque : avancement, catégories, journal et langues.", "Library generation: progress, categories, log and languages.")) +
      text(["Le bouton <b>Génération de la bibliothèque</b> lance ou reprend la fabrication, langue par langue. L'écran montre les échantillons, l'avancement, le temps restant, le poids audio, le détail par catégorie et un journal. Le panneau <b>Langues de la bibliothèque</b> liste, pour chaque langue, les extraits prêts et les projets qui s'en servent. Une langue peut être mise en pause et reprise. <i>Ajouter une langue</i> calcule une langue pour toute la bibliothèque. Une langue qu'aucun projet n'utilise peut être libérée : ses extraits et ses écoutes en cache sont supprimés, et pourront être recalculés."],
           ["The <b>Library generation</b> button starts or resumes the build, one language at a time. The screen shows samples, progress, time left, audio size, a breakdown by category and a log. The <b>Library languages</b> panel lists, for each language, the samples ready and the projects using it. A language can be paused and resumed. <i>Add a language</i> computes one language for the whole library. A language no project uses can be released: its samples and cached listening are deleted, and can be recomputed."]),
      ("Bibliothèques", "Libraries"))

d.add(title(("Voix clonées", "Cloned voices"), ("Votre bibliothèque de voix clonées", "Your library of cloned voices")) +
      shot("clonees", ("Voix clonées, groupées par source, avec la fiche de la voix sélectionnée.", "Cloned voices, grouped by source, with the selected voice's record.")) +
      text(["Les voix clonées ont leur propre bibliothèque, en lignes à colonnes alignées avec une onde pleine largeur. À gauche, les filtres : type de source (jeu, film, série, autre), source, genre, langue, étiquettes et usage. <b>Grouper par</b> source, personnage ou rien. La fiche de la voix, à droite, se modifie : nom, personnage d'origine, source, genre, étiquettes, texte de référence. Elle permet un essai sur une réplique, <b>Choisir pour</b> le personnage affiché et la suppression de la voix."],
           ["Cloned voices have their own library, in rows with aligned columns and a full-width waveform. On the left, filters: source type (game, film, series, other), source, gender, language, tags and usage. <b>Group by</b> source, character or nothing. The voice's record, on the right, is editable: name, original character, source, gender, tags, reference text. It allows a test on a line, <b>Use for</b> the displayed character, and deleting the voice."]),
      ("Bibliothèques", "Libraries"))

d.add(title(("Cloner une voix", "Clone a voice"), ("Un fichier ou un lien", "A file or a link")) +
      shot("cloner", ("La page Cloner une voix : zone de dépôt, lien web et voix déjà clonées.", "The Clone a voice page: drop zone, web link and voices already cloned."), width="96mm") +
      steps([("Déposez un fichier audio ou vidéo (MP3, M4A, WAV, MP4…), ou collez un lien web (YouTube et autres sites, audio seul) puis « Analyser le lien ».", "Drop an audio or video file (MP3, M4A, WAV, MP4…), or paste a web link (YouTube and other sites, audio only) then “Analyze the link”."),
             ("Choisissez un extrait de 15 à 25 secondes où la voix est claire et seule. La langue parlée se règle ou se détecte.", "Pick a 15 to 25 second excerpt where the voice is clear and alone. The spoken language can be set or detected."),
             ("Vérifiez la transcription automatique et corrigez-la. Le nom reprend celui du fichier.", "Check the automatic transcript and correct it. The name takes the file's."),
             ("Cochez la case qui certifie votre droit sur cette voix, puis ajoutez-la.", "Tick the box certifying your right to this voice, then add it.")]) +
      note(("N'utilisez que des voix dont vous avez le droit : la vôtre, celle d'une personne qui a donné son accord, ou une voix libre de droits.",
            "Only use voices you have the right to use: your own, a person's who agreed, or a royalty-free voice.")),
      ("Bibliothèques", "Libraries"))

d.add(title(("Répliques", "Lines"), ("Toutes les répliques au même endroit", "All the lines in one place")) +
      shot("repliques", ("La base de répliques : sources, étiquettes, langues et durées.", "The line database: sources, tags, languages and lengths."), width="100mm") +
      text(["Les répliques envoyées par d'autres outils (mTALKIE, par exemple) arrivent dans cette base, par la boîte de réception. La recherche plein texte ignore les accents. Les filtres couvrent la source, les étiquettes (rire, cri, insulte, salut, question, menace, exclamation), la langue, la durée et le personnage d'origine. Chaque ligne se réécoute ; « texte seul » signale une réplique sans audio. <b>Attribuer…</b> rattache une réplique à un personnage, en mode <i>inspiration</i> (réécrite avant d'être dite) ou <i>texte d'origine</i> (essais privés seulement). <b>Exporter…</b> écrit un CSV ou un JSON. On supprime une ou plusieurs répliques (clic, ⌘, ⇧, Retour arrière) ou toute une source ; les fichiers audio sont effacés aussi."],
           ["Lines sent by other tools (mTALKIE, for example) arrive in this database through the inbox. Full-text search ignores accents. Filters cover source, tags (laugh, scream, insult, greeting, question, threat, exclamation), language, length and original speaker. Each row can be replayed; “text only” flags a line with no audio. <b>Assign…</b> attaches a line to a character, in <i>inspiration</i> mode (rewritten before being spoken) or <i>original text</i> mode (private tests only). <b>Export…</b> writes a CSV or a JSON. You can delete one or several lines (click, ⌘, ⇧, Backspace) or a whole source; the audio files are erased too."]),
      ("Bibliothèques", "Libraries"))

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.opener("5", ("Modèles, réglages, guide", "Models, settings, guide"),
         ("Les modèles de voix, les réglages, le guide Premiers pas et la visite guidée.",
          "The voice models, the settings, the Getting Started guide and the guided tour."),
         "ui-5.jpg", ("Réglages", "Settings"))

d.add(title(("Modèles TTS", "TTS models"), ("Indispensables et facultatifs", "Essential and optional")) +
      shot("modeles", ("La page Modèles TTS : le moteur local et chaque modèle, avec son état et sa taille.", "The TTS models page: the local engine and each model, with its state and size.")) +
      text(["La page range les modèles en <b>indispensables</b> (moteur local, Qwen3 VoiceDesign, Qwen3 Base, Whisper) et <b>facultatifs</b> (Fish Audio Drama 3, Chatterbox multilingue, OmniVoice, Stable Audio SFX). Chaque ligne dit ce que fait le modèle, les langues qu'il parle, son état (installé, à installer), sa taille et une barre de téléchargement. <b>Vérifier</b> contrôle les fichiers. Le téléchargement vient de Hugging Face, avec reprise."],
           ["The page sorts models into <b>essential</b> (local engine, Qwen3 VoiceDesign, Qwen3 Base, Whisper) and <b>optional</b> (Fish Audio Drama 3, multilingual Chatterbox, OmniVoice, Stable Audio SFX). Each row says what the model does, the languages it speaks, its state (installed, to install), its size and a download bar. <b>Check</b> verifies the files. Downloads come from Hugging Face, with resume."]),
      ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Quatre cartes", "Four cards")) +
      shot_marked("reglages", [(53.6, 11.2), (53.6, 32.8), (97.5, 11.2), (97.5, 34.5)],
            [("Général : langue de l'interface (automatique par défaut), visite guidée à relancer, icône dans le Dock, la barre de menus ou les deux, dossier de la bibliothèque.", "General: interface language (automatic by default), guided tour to replay, icon in the Dock, the menu bar or both, library folder."),
             ("Mises à jour : installation automatique, version installée, recherche à la main.", "Updates: automatic install, installed version, manual check."),
             ("Serveur MCP : transport stdio, commande à copier pour déclarer le serveur dans un agent, liste des 20 outils.", "MCP server: stdio transport, command to copy to declare the server in an agent, list of the 20 tools."),
             ("Journal des appels agent : heure et nom de chaque outil appelé.", "Agent call log: time and name of each tool called.")]) +
      text(["La recherche de mise à jour se fait chaque jour dans les releases GitHub. Avec l'installation automatique, mCASTING vérifie la signature, remplace l'appli et se relance, jamais pendant un calcul."],
           ["The update check runs daily on the GitHub releases. With automatic install, mCASTING verifies the signature, replaces the app and relaunches, never during a computation."]),
      ("Réglages", "Settings"))

d.add(title(("Premiers pas", "Getting Started"), ("Une question par écran", "One question per screen")) +
      text(["Le guide occupe toute la fenêtre : étapes à gauche (coche verte une fois faites), contenu centré dans une colonne de 860 px au plus, barre du bas avec « Plus tard », le compteur, « Retour » et l'action principale. Il s'ouvre au premier lancement, à chaque nouveau projet et depuis le menu."],
           ["The guide fills the whole window: steps on the left (green check once done), content centered in a column of at most 860 px, bottom bar with “Later”, the counter, “Back” and the primary action. It opens on first launch, for every new project and from the menu."]) +
      shot("guide-1", ("1. Projet : nom, dossier, langues des voix.", "1. Project: name, folder, voice languages.")),
      ("Réglages", "Settings"))

d.add(title(("Premiers pas", "Getting Started"), ("Où fabriquer les voix", "Where to make the voices")) +
      shot("guide-4", ("4. Voix : sur ce Mac, sur un autre ordinateur ou en ligne. Le choix conseillé est marqué.", "4. Voices: on this Mac, on another computer or online. The recommended choice is marked.")) +
      text(["Les étapes suivantes (Écoute, Créatures, Bibliothèque) reprennent la même mise en page. Sur un autre ordinateur, on saisit l'adresse du serveur et on clique sur « Tester » ; avec un service en ligne, on saisit la clé ElevenLabs et le solde s'affiche."],
           ["The next steps (Listening, Creatures, Library) use the same layout. On another computer, you enter the server address and click “Test”; with an online service, you enter the ElevenLabs key and the balance appears."]),
      ("Réglages", "Settings"))

d.add(title(("Visite guidée", "Guided tour"), ("Dix étapes, une zone à la fois", "Ten steps, one area at a time")) +
      text(["La visite, ajoutée en 2.7.0, passe par dix zones. Un halo orange entoure la zone, le reste reste assombri et une carte avec une flèche l'explique. ← → avancent et reculent, Échap quitte. Elle se lance seule une fois, et se relance depuis le menu Aide ou les Réglages."],
           ["The tour, added in 2.7.0, goes through ten areas. An orange halo surrounds the area, the rest stays dimmed and a card with an arrow explains it. ← → move forward and back, Esc quits. It starts by itself once, and can be replayed from the Help menu or from Settings."]) +
      shot("visite-3", ("Étape 3 : la colonne des personnages est éclairée, le reste s'assombrit.", "Step 3: the character column is lit, the rest dims.")) +
      text(["Bienvenue · Projets · Personnages · Personnage choisi · Recherche · Écouter et choisir · Voix clonées · Répliques · Livrer le casting · Calculs et agent."],
           ["Welcome · Projects · Characters · Selected character · Search · Listen and choose · Cloned voices · Lines · Delivering the casting · Jobs and agent."]),
      ("Réglages", "Settings"))

d.add(title(("Comportements", "Behaviors"), ("Langues, mouvement, accessibilité", "Languages, motion, accessibility")) +
      bullets([("<b>Ouverture.</b> La fenêtre principale s'ouvre centrée sur l'écran du pointeur, à la dernière taille choisie. La position n'est jamais restaurée.", "<b>Opening.</b> The main window opens centered on the pointer's screen, at the last size chosen. The position is never restored."),
               ("<b>Quatre langues d'interface.</b> Français (rédigé en premier), anglais, espagnol, italien : mêmes clés, aucun texte écrit en dur. La langue suit celle du système, avec l'anglais par défaut. Les langues des voix sont indépendantes ; leurs noms s'affichent dans leur écriture.", "<b>Four interface languages.</b> French (written first), English, Spanish, Italian: same keys, no hard-coded text. The language follows the system, with English as the default. Voice languages are independent; their names appear in their own script."),
               ("<b>Thèmes.</b> Clair sable et sombre selon le système ; chaque couleur est définie pour les deux.", "<b>Themes.</b> Sand light and dark following the system; every color is defined for both."),
               ("<b>Mouvement.</b> « Réduire les animations » rend le splash fixe ; les animations n'emploient que l'opacité et les transformations.", "<b>Motion.</b> “Reduce motion” makes the splash still; animations use only opacity and transforms."),
               ("<b>Accessibilité.</b> Les actions ne sont jamais imbriquées dans une carte cliquable, chaque bouton a un libellé explicite, les noms tronqués ont une infobulle, et depuis 2.7.1 les lignes de personnage sont activables par VoiceOver et par les outils de pilotage.", "<b>Accessibility.</b> Actions are never nested inside a clickable card, every button has an explicit label, truncated names have a tooltip, and since 2.7.1 character rows can be activated by VoiceOver and by driving tools."),
               ("<b>Discrétion.</b> Le lancement avec <code>--silent</code> ouvre l'appli sans la mettre au premier plan, pour les essais automatisés.", "<b>Discretion.</b> Launching with <code>--silent</code> opens the app without bringing it to the front, for automated tests."),
               ("<b>Calcul.</b> Un seul calcul lourd à la fois. L'état s'affiche dans la barre du haut : point orange qui clignote pendant un calcul, détail et progression au clic.", "<b>Compute.</b> One heavy computation at a time. The state appears in the top bar: an orange dot blinks during a computation, with details and progress on click.")]),
      ("Réglages", "Settings"))

d.chapter("6", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mCASTING fait partie du DESKTOP MAC TOOLKIT. Code source et versions notarisées : github.com/starbudweiser/mCASTING, licence MIT. Fourni tel quel, sans garantie : n'utilisez que des voix dont vous avez le droit.",
               "mCASTING is part of the DESKTOP MAC TOOLKIT. Source code and notarized releases: github.com/starbudweiser/mCASTING, MIT license. Provided as is, without warranty: only use voices you have the right to use.") +
      text(["♥ Soutenir le projet : github.com/sponsors/starbudweiser. C'est facultatif et aucune fonction n'en dépend."],
           ["♥ Support the project: github.com/sponsors/starbudweiser. It is optional and no feature depends on it."]) +
      stats([("600", ("recettes de voix", "voice recipes")), ("10", ("langues de projet", "project languages")), ("8", ("écrans", "screens")), ("4", ("langues d'interface", "interface languages"))]),
      ("Licence", "License"))
