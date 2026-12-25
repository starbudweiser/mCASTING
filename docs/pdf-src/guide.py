"""mCASTING, document « Guide de l'utilisateur » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-interface.jpg")
d.version, d.date = "2.10.0", ["25 décembre 2026", "December 25, 2026"]
d.cover(("Choisir à l'oreille une voix IA pour chaque personnage, sur votre Mac, puis transmettre le casting à votre projet.",
         "Pick an AI voice for every character by ear, on your Mac, then hand the casting to your project."))
d.toc()

# 1 ------------------------------------------------------------------------------------------------------------------------------
S = ("Démarrer", "Start")
d.opener("1", ("Démarrer", "Getting started"),
         ("Installer l'appli, puis répondre aux questions du guide « Premiers pas ».",
          "Install the app, then answer the questions of the Getting started guide."), "ui-3.jpg", S)

d.add(title(("Installation", "Installation"), ("Ce qu'il faut", "What you need")) +
      table((["Élément", "Détail"], ["Item", "Detail"]),
            [(["Mac", "Puce Apple (M1 ou plus récente)"], ["Mac", "Apple silicon (M1 or later)"]),
             (["Système", "macOS 15 ou plus récent"], ["System", "macOS 15 or later"]),
             (["Modèles indispensables", "Environ 9 Go à télécharger"], ["Essential models", "About 9 GB to download"]),
             (["Bibliothèque", "Environ 40 Mo pour deux langues"], ["Library", "About 40 MB for two languages"])]) +
      steps([("Téléchargez la dernière version sur <code>github.com/starbudweiser/mCASTING/releases</code>.", "Download the latest version from <code>github.com/starbudweiser/mCASTING/releases</code>."),
             ("Décompressez le fichier et placez <code>mCASTING.app</code> dans Applications.", "Unzip it and move <code>mCASTING.app</code> to Applications."),
             ("Ouvrez l'appli. Au premier besoin, elle installe son propre moteur (Python isolé et mlx-audio) dans son dossier de données.",
              "Open the app. When first needed, it installs its own engine (isolated Python and mlx-audio) in its data folder.")]) +
      note(("L'interface suit la langue du Mac : français, anglais, espagnol ou italien. Aucun compte n'est demandé.",
            "The interface follows the Mac's language: French, English, Spanish or Italian. No account is required.")), S)

d.add(title(("Premiers pas", "Getting started"), ("Une question par écran", "One question per screen")) +
      shot("guide-1", ("Première étape : nom, dossier et langues du projet.", "First step: project name, folder and languages."), width="100%") +
      text(["Le guide s'ouvre au premier lancement, à chaque nouveau projet et depuis le menu de l'icône. « Plus tard » le ferme à tout moment."],
           ["The guide opens at first launch, for each new project and from the icon's menu. “Later” closes it at any time."]), S)

d.add(title(("Premiers pas", "Getting started"), ("Les étapes", "The steps")) +
      table((["Étape", "Ce que vous faites"], ["Step", "What you do"]),
            [(["Projet", "Nom, dossier où écrire <code>casting.json</code>, une ou deux langues."], ["Project", "Name, folder where <code>casting.json</code> goes, one or two languages."]),
             (["Préparation", "Choisir si une IA prépare le projet : celle que vous utilisez, une IA installée sur le Mac, ou aucune."], ["Preparation", "Choose whether an AI prepares the project: the one you use, one installed on the Mac, or none."]),
             (["Dialogues", "Déposer un projet JSON, un tableau CSV ou un texte « NOM : réplique »."], ["Dialogue", "Drop a JSON project, a CSV table or a “NAME: line” text."]),
             (["Voix", "Fabriquer les voix sur ce Mac, sur un autre ordinateur du réseau ou avec ElevenLabs."], ["Voices", "Make the voices on this Mac, on another computer of the network or with ElevenLabs."]),
             (["Écoute", "Comparer les modèles cochés sur vos répliques et garder celui qui jouera (voix sur ce Mac)."], ["Listening", "Compare the ticked models on your lines and keep the one that will act (voices on this Mac)."]),
             (["Créatures", "Affichée si des personnages ne sont pas humains."], ["Creatures", "Shown when some characters are not human."]),
             (["Bibliothèque", "Lancer la fabrication des voix."], ["Library", "Start making the voices."])]) +
      note(("Pour un nouveau projet après la première configuration, le guide garde les choix de voix et ne pose que les premières questions.",
            "For a new project after the first setup, the guide keeps the voice choices and only asks the first questions.")) +
      text(["Une visite guidée de dix étapes présente ensuite la fenêtre. Elle se relance depuis le menu Aide ou les Réglages."],
           ["A ten-step guided tour then presents the window. You can replay it from the Help menu or Settings."]), S)

# 2 ------------------------------------------------------------------------------------------------------------------------------
C = ("Casting", "Casting")
d.opener("2", ("Le casting", "Casting"),
         ("Des personnages à gauche, des voix à droite, et vos oreilles pour décider.",
          "Characters on the left, voices on the right, and your ears to decide."), "dev-4.jpg", C, right=True)

d.add(title(("Fenêtre", "Window"), ("L'écran Casting", "The Casting screen")) +
      shot_marked("g-casting", [(19, 16), (44, 21), (44, 34), (44, 54), (84, 7)],
                  [("Les personnages : voix choisie en vert, « sans voix » en orange.", "The characters: chosen voice in green, “no voice” in orange."),
                   ("Le personnage choisi et son interprétation.", "The selected character and its delivery."),
                   ("Recherche et filtres : genre, âge, ton, langue, favoris, voix clonées.", "Search and filters: gender, age, tone, language, favorites, cloned voices."),
                   ("Une voix : ▶ pour l'écouter, « Choisir » pour l'attribuer.", "A voice: ▶ to listen, “Choose” to assign it."),
                   ("« Écrire casting.json » quand le casting est prêt.", "“Write casting.json” when the casting is ready.")]), C)

d.add(title(("Écouter", "Listening"), ("Comparer et choisir", "Compare and choose")) +
      text(["Au survol d'une voix apparaissent ses outils."], ["Hover a voice to show its tools."]) +
      table((["Outil", "Effet"], ["Tool", "What it does"]),
            [(["Menu de langue", "Écouter la voix dans une autre langue, ou avec un texte libre."], ["Language menu", "Hear the voice in another language, or with your own text."]),
             (["Réplique du perso", "Faire dire une réplique du personnage par cette voix."], ["Character line", "Have this voice say one of the character's lines."]),
             (["Comparer", "Mettre la voix de côté et l'écouter contre la voix choisie (A / B)."], ["Compare", "Set the voice aside and hear it against the chosen one (A / B)."]),
             (["Étoile", "Ajouter la voix aux favoris."], ["Star", "Add the voice to favorites."])]) +
      h3(("Fidèle ou Expressive", "Faithful or Expressive")) +
      text(["<b>Fidèle</b> garde le timbre exact de l'extrait. <b>Expressive</b> applique l'interprétation choisie (neutre, fatigué, joyeux, en colère ou votre consigne) et le timbre n'est alors qu'approché."],
           ["<b>Faithful</b> keeps the exact timbre of the sample. <b>Expressive</b> applies the chosen delivery (neutral, tired, joyful, angry or your own direction) and the timbre is then only approximate."]) +
      h3(("Aller vite", "Going fast")) +
      text(["Sélectionnez plusieurs personnages avec ⌘ ou ⇧, puis « Assigner au hasard ». Le clic droit propose aussi de retirer les voix."],
           ["Select several characters with ⌘ or ⇧, then “Assign at random”. Right-click also removes voices."]), C)

d.add(title(("Personnage", "Character"), ("La fiche", "The character sheet")) +
      shot("fiche", ("Fiche du personnage : identité, répliques, interprétation.", "Character sheet: identity, lines, delivery."), width="100%") +
      text(["Modifiez le nom, le rôle, les notes et les répliques d'exemple, essayez chaque réplique et retrouvez celles attribuées depuis la base."],
           ["Edit the name, role, notes and sample lines, try each line and find those assigned from the line database."]), C)

d.add(title(("Créatures", "Creatures"), ("Voix, effets et cris", "Voices, effects and cries")) +
      shot("g-creatures", ("Étape Créatures du guide.", "Creatures step of the guide."), width="100%") +
      text(["Pour chaque créature ou animal, l'appli propose trois voix, des effets (très grave, grondant, aigu, écho…) et un cri sans paroles, fabriqué par Stable Audio 3 (3,5 Go). <code>casting.json</code> reprend l'effet avec son équivalent ffmpeg."],
           ["For each creature or animal, the app suggests three voices, effects (very deep, growling, high, echo…) and a wordless cry made by Stable Audio 3 (3.5 GB). <code>casting.json</code> keeps the effect with its ffmpeg equivalent."]), C)

# 3 ------------------------------------------------------------------------------------------------------------------------------
V = ("Voix", "Voices")
d.opener("3", ("Les voix", "Voices"),
         ("Une bibliothèque de 600 voix fabriquées sur le Mac, et les voix que vous clonez.",
          "A library of 600 voices made on the Mac, plus the voices you clone."), "ui-4.jpg", V)

d.add(title(("Bibliothèque", "Library"), ("600 voix", "600 voices")) +
      shot("bibliotheque", ("Bibliothèque de voix et fiche d'une voix.", "Voice library and a voice sheet."), width="100%") +
      text(["150 voix d'hommes, 150 de femmes, 60 d'enfants, 120 d'animaux et 120 de créatures. Chacune a un extrait dans les langues de vos projets. La fiche montre sa description et permet un essai sur votre phrase."],
           ["150 men, 150 women, 60 children, 120 animals and 120 creatures. Each has a sample in your projects' languages. The sheet shows its description and lets you try it on your own sentence."]), V)

d.add(title(("Langues", "Languages"), ("Une ou deux par projet", "One or two per project")) +
      shot("langues-projet", ("Langues du projet, par le bouton ＋ de la colonne de gauche.", "Project languages, from the ＋ button in the left column."), width="88%") +
      text(["Les extraits se calculent dans 10 langues : français, anglais, allemand, espagnol, italien, portugais, russe, chinois, japonais et coréen. Une langue déjà calculée n'est jamais refaite.",
            "Une voix peut aussi être écoutée dans d'autres langues si un modèle installé les parle. Elle garde son timbre, avec parfois un léger accent."],
           ["Samples are computed in 10 languages: French, English, German, Spanish, Italian, Portuguese, Russian, Chinese, Japanese and Korean. A computed language is never redone.",
            "A voice can also be heard in other languages when an installed model speaks them. It keeps its timbre, sometimes with a slight accent."]) +
      note(("L'écran de génération permet de mettre une langue en pause, de libérer une langue inutilisée et de vider le cache des essais. Les extraits de la bibliothèque et les voix clonées ne sont pas touchés par ce vidage.",
            "The generation screen lets you pause a language, free an unused one and clear the preview cache. Library samples and cloned voices are not touched by that cleanup.")), V)

d.add(title(("Clonage", "Cloning"), ("Cloner une voix", "Clone a voice")) +
      shot("cloner", ("Écran de clonage.", "Cloning screen."), width="80%") +
      steps([("Déposez un fichier audio ou vidéo, ou collez un lien web (piste audio seule).", "Drop an audio or video file, or paste a web link (audio only)."),
             ("Choisissez un extrait de 15 à 25 secondes, une seule voix, sans musique.", "Choose a 15 to 25 second excerpt, a single voice, no music."),
             ("Vérifiez la langue parlée et la transcription.", "Check the spoken language and the transcript."),
             ("Cochez la case certifiant que vous avez le droit d'utiliser cette voix, puis créez-la.", "Tick the box confirming you have the right to use this voice, then create it.")]), V)

d.add(title(("Voix clonées", "Cloned voices"), ("Les classer", "Keeping them sorted")) +
      text(["L'écran <b>Voix clonées</b> filtre par type de source (jeu, film, série, autre), source, genre, langue, étiquettes et usage, et regroupe par source ou par personnage.",
            "La fiche d'une voix se modifie : nom, personnage d'origine, personne clonée, comédien de doublage, source, genre et étiquettes. « Remplacer le fichier… » change l'extrait sans toucher au casting."],
           ["The <b>Cloned voices</b> screen filters by source type (game, film, series, other), source, gender, language, tags and use, and groups by source or character.",
            "A voice's record can be edited: name, original character, person cloned, dubbing actor, source, gender and tags. “Replace file…” changes the sample without touching the casting."]) +
      note(("Supprimer une voix clonée efface son extrait et ses écoutes en cache ; les personnages qui l'avaient choisie n'ont plus de voix. L'appli demande confirmation.",
            "Deleting a cloned voice erases its sample and cached listens; characters that used it have no voice any more. The app asks for confirmation.")) +
      pull(("N'utilisez que des voix dont vous avez le droit.", "Only use voices you have the right to use.")), V)

d.add(title(("Répliques", "Lines"), ("La base de répliques", "The line database")) +
      shot("repliques", ("Répliques reçues, avec recherche et filtres.", "Received lines, with search and filters."), width="100%") +
      text(["mTALKIE ou tout outil peut déposer des répliques dans la boîte de réception. Cherchez-les, écoutez-les, attribuez-en à un personnage : « Inspiration » (réécrite avant d'être dite) ou « Texte d'origine » (essais privés seulement). « Exporter… » écrit les répliques affichées en CSV ou en JSON."],
           ["mTALKIE or any tool can drop lines into the inbox. Search them, listen, assign some to a character: “Inspiration” (rewritten before being spoken) or “Original text” (private tests only). “Export…” writes the shown lines as CSV or JSON."]), V)

# 4 ------------------------------------------------------------------------------------------------------------------------------
P = ("Projets", "Projects")
d.opener("4", ("Projets et agents", "Projects and agents"),
         ("Suivre chaque projet, livrer le casting et laisser un agent préparer le travail.",
          "Follow each project, deliver the casting and let an agent prepare the work."), "dev-5.jpg", P, right=True)

d.add(title(("Projets", "Projects"), ("La liste", "The list")) +
      shot("projets", ("Une carte par projet.", "One card per project."), width="82%") +
      text(["Chaque carte donne les langues, le nombre de personnages castés et l'état de <code>casting.json</code>. « Importer un projet… » lit un fichier JSON. La corbeille retire le projet de mCASTING ; son dossier et son <code>casting.json</code> restent en place."],
           ["Each card shows the languages, the number of cast characters and the state of <code>casting.json</code>. “Import a project…” reads a JSON file. The trash button removes the project from mCASTING; its folder and <code>casting.json</code> stay."]) +
      h3(("Livrer le casting", "Deliver the casting")) +
      text(["« Écrire casting.json » demande que le dossier du projet soit choisi. Le fichier contient, pour chaque personnage casté, la voix, ses extraits par langue, l'interprétation, l'effet, le cri et les répliques attribuées."],
           ["“Write casting.json” needs a project folder. The file holds, for each cast character, the voice, its samples per language, the delivery, the effect, the cry and the assigned lines."]), P)

d.add(title(("Agents", "Agents"), ("Serveur MCP et skill", "MCP server and skill")) +
      text(["À l'étape Préparation, « Installer dans mes IA » ajoute le skill mCASTING et le serveur MCP à Claude Code, Codex, Cursor ou Claude Desktop, après confirmation. Chaque fichier de réglages modifié est sauvegardé à côté.",
            "Vous pouvez aussi copier la commande affichée dans <b>Réglages</b> :"],
           ["At the Preparation step, “Install in my AIs” adds the mCASTING skill and MCP server to Claude Code, Codex, Cursor or Claude Desktop, after you confirm. Each settings file changed is backed up next to it.",
            "You can also copy the command shown in <b>Settings</b>:"]) +
      wide('<pre>claude mcp add --scope user mcasting -- \\\n  "/Applications/mCASTING.app/Contents/MacOS/mcasting-mcp"</pre>') +
      text(["Demandez ensuite : « Importe ce projet dans mCASTING. » L'agent construit la liste des personnages, vous choisissez les voix à l'oreille, puis il génère les répliques d'après <code>casting.json</code>.",
            "Avec Ollama ou LM Studio sur le Mac, mCASTING peut analyser les personnages (genre, âge, humain ou non, description de voix) sans rien envoyer sur Internet."],
           ["Then ask: “Import this project into mCASTING.” The agent builds the character list, you choose the voices by ear, then it generates the lines from <code>casting.json</code>.",
            "With Ollama or LM Studio on the Mac, mCASTING can analyse the characters (gender, age, human or not, voice description) without sending anything online."]), P)

# 5 ------------------------------------------------------------------------------------------------------------------------------
R = ("Référence", "Reference")
d.opener("5", ("Réglages et dépannage", "Settings and help"),
         ("Modèles, réglages, confidentialité et les problèmes courants.",
          "Models, settings, privacy and common problems."), "dev-3.jpg", R)

d.add(title(("Modèles", "Models"), ("Les modèles de voix", "Voice models")) +
      table((["Modèle", "Taille", "Rôle"], ["Model", "Size", "Role"]),
            [(["Qwen3-TTS VoiceDesign", "3,1&nbsp;Go", "Indispensable : crée les voix."], ["Qwen3-TTS VoiceDesign", "3.1&nbsp;GB", "Essential: creates the voices."]),
             (["Qwen3-TTS Base", "4,2&nbsp;Go", "Indispensable : clone et dit les répliques."], ["Qwen3-TTS Base", "4.2&nbsp;GB", "Essential: clones and speaks the lines."]),
             (["Whisper large v3 turbo", "1,6&nbsp;Go", "Indispensable : transcrit les extraits."], ["Whisper large v3 turbo", "1.6&nbsp;GB", "Essential: transcribes samples."]),
             (["Fish Audio Drama 3", "22&nbsp;Go", "Voix d'acteur, plus lente."], ["Fish Audio Drama 3", "22&nbsp;GB", "Actor voice, slower."]),
             (["Chatterbox multilingue", "2,7&nbsp;Go", "Voix expressive."], ["Chatterbox multilingual", "2.7&nbsp;GB", "Expressive voice."]),
             (["OmniVoice", "1,3&nbsp;Go", "Voix rapide pour Mac modestes."], ["OmniVoice", "1.3&nbsp;GB", "Fast voice for modest Macs."]),
             (["Stable Audio 3 Small SFX", "3,5&nbsp;Go", "Cris de créatures."], ["Stable Audio 3 Small SFX", "3.5&nbsp;GB", "Creature cries."])]) +
      text(["Un modèle déjà présent sur le Mac (cache Hugging Face, dossier partagé comme « Modèles IA », ComfyUI ou dossier choisi dans les Réglages) est réutilisé. Un modèle facultatif téléchargé par mCASTING peut être désinstallé.",
            "Le guide conseille un modèle qui occupe moins de la moitié de la mémoire et masque ceux qui dépassent 70 %. Fish Audio et Stable Audio ont leur propre licence : lisez-la avant tout usage commercial."],
           ["A model already on the Mac (Hugging Face cache, a shared folder such as “AI Models”, ComfyUI or a folder chosen in Settings) is reused. An optional model downloaded by mCASTING can be uninstalled.",
            "The guide recommends a model using less than half the memory and hides those above 70%. Fish Audio and Stable Audio have their own licenses: read them before any commercial use."]), R)

d.add(title(("Réglages", "Settings"), ("Et confidentialité", "And privacy")) +
      table((["Réglage", "Choix"], ["Setting", "Choices"]),
            [(["Icône de l'appli", "Dock, barre de menus ou les deux"], ["App icon", "Dock, menu bar or both"]),
             (["Visite guidée", "Relancer la visite"], ["Guided tour", "Replay the tour"]),
             (["Dossier de la bibliothèque", "Ouvrir dans le Finder"], ["Library folder", "Open in Finder"]),
             (["Modèles IA", "Dossier automatique ou choisi"], ["AI models", "Automatic or chosen folder"]),
             (["Mises à jour", "Vérification quotidienne, installation automatique au choix"], ["Updates", "Daily check, optional automatic install"]),
             (["Serveur MCP", "Commande à copier, outils, journal des appels"], ["MCP server", "Command to copy, tools, call log"])]) +
      text(["Projets, extraits et voix sont rangés sur le Mac, dans <code>~/Library/Application Support/mCASTING/</code>. Les modèles vont dans le dossier partagé ou le cache Hugging Face.",
            "Internet sert au téléchargement du moteur et des modèles, aux mises à jour, aux liens web à cloner et, si vous les choisissez, au serveur de voix ou à ElevenLabs. Les clés sont dans le Trousseau. Avec ElevenLabs, chaque génération affiche son coût en crédits et attend votre accord."],
           ["Projects, samples and voices are stored on the Mac, in <code>~/Library/Application Support/mCASTING/</code>. Models go to the shared folder or the Hugging Face cache.",
            "The Internet is used to download the engine and models, for updates, for web links to clone and, if you choose them, for a voice server or ElevenLabs. Keys are kept in the Keychain. With ElevenLabs, each generation shows its cost in credits and waits for your approval."]), R)

d.add(title(("Dépannage", "Troubleshooting"), ("Questions courantes", "Common questions")) +
      cards([("La génération est lente", "Un seul calcul tourne à la fois. Le premier essai charge le modèle en mémoire.", "Generation is slow", "Only one computation runs at a time. The first try loads the model into memory."),
             ("Un modèle manque dans le guide", "Il demande trop de mémoire pour ce Mac. L'écran Modèles TTS les liste tous.", "A model is missing from the guide", "It needs too much memory for this Mac. The TTS models screen lists them all."),
             ("Une voix a un accent", "La langue écoutée n'est pas une langue du projet. Ajoutez-la au projet pour obtenir un extrait natif.", "A voice has an accent", "The listened language is not a project language. Add it to the project to get a native sample."),
             ("« Écrire casting.json » est grisé", "Choisissez d'abord le dossier du projet avec le bouton dossier.", "“Write casting.json” is greyed out", "Choose the project folder first with the folder button."),
             ("Mon agent ne voit pas mCASTING", "Installez-le depuis le guide ou avec la commande des Réglages, puis relancez l'agent.", "My agent does not see mCASTING", "Install it from the guide or with the Settings command, then restart the agent."),
             ("Le calcul s'est arrêté", "La génération de la bibliothèque reprend où elle en était avec « Lancer ».", "The computation stopped", "Library generation resumes where it was with “Start”.")]), R)

d.add(title(("Licence", "License"), ("Libre et gratuit", "Free and open source")) +
      identity("mCASTING fait partie du DESKTOP MAC TOOLKIT.", "mCASTING is part of the DESKTOP MAC TOOLKIT.") +
      text(["Licence MIT. Fait par Starbudweiser et Claude Code (Anthropic). Fourni en l'état."],
           ["MIT license. Made by Starbudweiser and Claude Code (Anthropic). Provided as is."]) +
      stats([("600", ("voix dans la bibliothèque", "voices in the library")), ("10", ("langues d'extraits", "sample languages")), ("4", ("langues d'interface", "interface languages"))]),
      R)
