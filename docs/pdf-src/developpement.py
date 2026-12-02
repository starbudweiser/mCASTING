"""mCASTING, document « Développement » (FR | EN)."""
from socle_pdf import *

d = Doc("developpement", ("Dossier de développement", "Development guide"), "cover-developpement.jpg")
d.cover(("Architecture, données, moteurs de voix, formats d'échange, serveur MCP, compilation et historique des versions, à jour de la 2.7.3.",
         "Architecture, data, voice engines, exchange formats, MCP server, build and version history, up to date with 2.7.3."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Vue d'ensemble", "Overview"),
         ("Une appli macOS qui fait le casting de voix IA locales, et un serveur MCP qui partage son code.",
          "A macOS app that casts local AI voices, and an MCP server that shares its code."),
         "dev-1.jpg", ("Vue d'ensemble", "Overview"))

d.add(title(("Présentation", "Introduction"), ("Ce que fait mCASTING", "What mCASTING does")) +
      text(["Pour tout projet qui a besoin de voix (jeu, vidéo, voix off, bande-annonce, livre audio), mCASTING décrit les personnages, fait écouter 600 voix, laisse choisir une voix par personnage à l'oreille, puis remet le résultat à un agent IA ou à un script dans un fichier <code>casting.json</code>."],
           ["For any project that needs voices (game, video, voice-over, trailer, audiobook), mCASTING describes the characters, lets you listen to 600 voices, lets you pick one voice per character by ear, then hands the result to an AI agent or a script in a <code>casting.json</code> file."], tags=True) +
      h3(("Ce qu'elle fait", "What it does")) +
      bullets([("Casting par projet, avec une ou deux langues parmi 10.", "Casting per project, with one or two languages out of 10."),
               ("Bibliothèque de 600 recettes de voix.", "Library of 600 voice recipes."),
               ("Clonage depuis un fichier ou un lien.", "Cloning from a file or a link."),
               ("Base de répliques alimentée par d'autres outils.", "Line database fed by other tools."),
               ("Voix de créatures et d'animaux.", "Creature and animal voices."),
               ("Serveur MCP de 20 outils.", "MCP server with 20 tools.")]) +
      h3(("Principes", "Principles")) +
      bullets([("Local par défaut : Apple Silicon, macOS 15, aucun envoi de données.", "Local by default: Apple Silicon, macOS 15, no data sent out."),
               ("La personne choisit à l'oreille, l'agent propose.", "The person chooses by ear, the agent suggests."),
               ("Un seul calcul lourd à la fois, appli et MCP confondus.", "One heavy computation at a time, app and MCP combined."),
               ("Rien de payant sans accord chiffré.", "Nothing paid without a priced consent.")]),
      ("Vue d'ensemble", "Overview"))

d.add(title(("Architecture", "Architecture"), ("Trois cibles, un seul cœur", "Three targets, one core")) +
      text(["<b>Core</b> contient toute la logique métier, sans dépendance à l'interface. Il est compilé dans l'appli et dans le serveur MCP, qui travaillent donc sur les mêmes fichiers avec les mêmes règles."],
           ["<b>Core</b> holds all the business logic, with no dependency on the interface. It is compiled into the app and the MCP server, so both work on the same files with the same rules."]) +
      cards([("App (SwiftUI)", "Fenêtres, guide, visite, casting, bibliothèques, clonage, réglages, 4 langues.", "App (SwiftUI)", "Windows, guide, tour, casting, libraries, cloning, settings, 4 languages."),
             ("Core (partagé)", "Données, stockage, SQLite, moteur de synthèse, import, export, créatures, voix distantes.", "Core (shared)", "Data, storage, SQLite, synthesis engine, import, export, creatures, remote voices."),
             ("MCP (exécutable)", "<code>mcasting-mcp</code> : JSON-RPC sur stdio, 20 outils, une ressource, une invite.", "MCP (executable)", "<code>mcasting-mcp</code>: JSON-RPC over stdio, 20 tools, one resource, one prompt."),
             ("Données et moteur", "Fichiers dans Application Support, Python 3.12 isolé (uv) et mlx-audio, modèles Hugging Face.", "Data and engine", "Files in Application Support, isolated Python 3.12 (uv) and mlx-audio, Hugging Face models.")]) +
      h3(("Flux principal", "Main flow")) +
      steps([("Projet, personnages et répliques : saisis, importés ou envoyés par un agent.", "Project, characters and lines: typed, imported or sent by an agent."),
             ("Choix du modèle de voix, bibliothèque calculée dans les langues du projet.", "Choice of voice model, library computed in the project's languages."),
             ("Casting à l'oreille, puis <code>casting.json</code> écrit dans le dossier du projet.", "Casting by ear, then <code>casting.json</code> written to the project folder."),
             ("L'agent ou le script génère les répliques définitives.", "The agent or script generates the final lines.")]),
      ("Vue d'ensemble", "Overview"))

d.add(title(("Architecture", "Architecture"), ("Choix techniques", "Technical choices")) +
      table((["Sujet", "Choix"], ["Topic", "Choice"]),
            [(["Langage", "Swift 5 et SwiftUI, compilés par swiftc sans projet Xcode : build simple, reproductible par script."], ["Language", "Swift 5 and SwiftUI, built with swiftc and no Xcode project: simple, scriptable build."]),
             (["Stockage", "JSON lisible, SQLite pour les répliques (FTS5 fourni par macOS)."], ["Storage", "Readable JSON, SQLite for the lines (FTS5 provided by macOS)."]),
             (["Synthèse", "mlx-audio dans un venv privé : modèles MLX, rien d'installé dans le système."], ["Synthesis", "mlx-audio in a private venv: MLX models, nothing installed system-wide."]),
             (["Agents", "Protocole MCP sur stdio : Claude Code, Codex, Cursor, Claude Desktop."], ["Agents", "MCP protocol over stdio: Claude Code, Codex, Cursor, Claude Desktop."]),
             (["Calcul", "Verrou flock sur <code>compute.lock</code> : une génération lourde à la fois."], ["Compute", "A flock lock on <code>compute.lock</code>: one heavy generation at a time."])]) +
      shot("casting", ("L'écran Casting, en sombre.", "The Casting screen, in dark mode."), width="100mm"),
      ("Vue d'ensemble", "Overview"))

d.add(title(("Dépôt", "Repository"), ("Organisation du code", "How the code is laid out")) +
      bi2("<pre>" + esc("""mCASTING/
├── Sources/
│   ├── Core/        logique partagée (appli + MCP)
│   │   ├── Models, Languages, Engine, Catalog
│   │   ├── LibraryGenerator, VoiceCloning
│   │   ├── LinesStore, InboxImporter
│   │   ├── ProjectImport, CastingExport
│   │   ├── AgentInstaller, DialogueAnalyzer
│   │   ├── Creatures, CreatureFX
│   │   ├── Hardware, SetupState
│   │   └── RemoteVoice (serveur, ElevenLabs)
│   ├── App/         interface SwiftUI
│   │   ├── App, AppState, Views, Setup, Tour
│   │   ├── CastingVoices, ClonesView, LinesView
│   │   ├── Theme (Flat Mat), L10n (4 langues)
│   │   └── Splash, About, Updater, Presence
│   └── MCP/main.swift   serveur mcasting-mcp
├── Resources/       Info.plist, skill/mcasting
├── assets/          icônes (appli, dossier)
├── docs/            documentation, captures, PDF
├── build_app.sh     compilation, signature, installation
└── release.sh       notarisation, publication GitHub""") + "</pre>",
          "<pre>" + esc("""mCASTING/
├── Sources/
│   ├── Core/        shared logic (app + MCP)
│   │   ├── Models, Languages, Engine, Catalog
│   │   ├── LibraryGenerator, VoiceCloning
│   │   ├── LinesStore, InboxImporter
│   │   ├── ProjectImport, CastingExport
│   │   ├── AgentInstaller, DialogueAnalyzer
│   │   ├── Creatures, CreatureFX
│   │   ├── Hardware, SetupState
│   │   └── RemoteVoice (server, ElevenLabs)
│   ├── App/         SwiftUI interface
│   │   ├── App, AppState, Views, Setup, Tour
│   │   ├── CastingVoices, ClonesView, LinesView
│   │   ├── Theme (Flat Mat), L10n (4 languages)
│   │   └── Splash, About, Updater, Presence
│   └── MCP/main.swift   mcasting-mcp server
├── Resources/       Info.plist, skill/mcasting
├── assets/          icons (app, folder)
├── docs/            documentation, screenshots, PDF
├── build_app.sh     build, sign, install
└── release.sh       notarization, GitHub release""") + "</pre>") +
      text(["Les noms sans extension, sous <code>Core</code> et <code>App</code>, sont des fichiers <code>.swift</code>."],
           ["Names without an extension, under <code>Core</code> and <code>App</code>, are <code>.swift</code> files."]),
      ("Vue d'ensemble", "Overview"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Données", "Data"),
         ("Des fichiers lisibles dans un seul dossier, lus avec tolérance, et des secrets rangés dans le Trousseau.",
          "Readable files in a single folder, read with tolerance, and secrets kept in the Keychain."),
         "dev-2.jpg", ("Données", "Data"), right=True)

d.add(title(("Stockage", "Storage")  , ("Un dossier, des fichiers simples", "One folder, simple files")) +
      text(["Tout vit dans <code>~/Library/Application Support/mCASTING/</code>. L'édition de développement utilise <code>mCASTING-dev</code>. <code>MCASTING_HOME</code> remplace ce dossier, pour les essais."],
           ["Everything lives in <code>~/Library/Application Support/mCASTING/</code>. The development edition uses <code>mCASTING-dev</code>. <code>MCASTING_HOME</code> replaces that folder, for tests."]) +
      table((["Fichier", "Contenu"], ["File", "Content"]),
            [(["projects.json", "Projets : langues, dossier, personnages, casting."], ["projects.json", "Projects: languages, folder, characters, casting."]),
             (["voices.json", "Recettes, extraits par langue, voix clonées et distantes."], ["voices.json", "Recipes, samples per language, cloned and remote voices."]),
             (["favorites.json", "Extraits marqués d'une étoile."], ["favorites.json", "Samples marked with a star."]),
             (["setup.json, jobs.json", "Avancement du guide ; générations en cours."], ["setup.json, jobs.json", "Guide progress; generations in progress."]),
             (["lines.sqlite, lines/", "Base des répliques (FTS5) et leur audio."], ["lines.sqlite, lines/", "Line database (FTS5) and its audio."]),
             (["Inbox/", "Paquets déposés par d'autres outils."], ["Inbox/", "Packages dropped by other tools."]),
             (["audio/", "<code>lib</code>, <code>clones</code>, <code>cache</code>, <code>preview</code>, <code>sfx</code>."], ["audio/", "<code>lib</code>, <code>clones</code>, <code>cache</code>, <code>preview</code>, <code>sfx</code>."]),
             (["engine/", "uv, venv Python privé, cache des modèles."], ["engine/", "uv, private Python venv, model cache."]),
             (["compute.lock, mcp.log", "Verrou du calcul ; journal des appels agent."], ["compute.lock, mcp.log", "Compute lock; agent call log."])]) +
      note(("Aucun secret dans ces fichiers : les clés vont dans le Trousseau (service mCASTING, comptes <code>server</code> et <code>elevenlabs</code>) ou dans <code>ELEVENLABS_API_KEY</code>.",
            "No secret in these files: keys go into the Keychain (service mCASTING, accounts <code>server</code> and <code>elevenlabs</code>) or <code>ELEVENLABS_API_KEY</code>.")),
      ("Données", "Data"))

d.add(title(("Modèle", "Model"), ("Voix et personnages", "Voices and characters")) +
      h3(("Voice, une voix de la bibliothèque", "Voice, a library voice")) +
      table((["Champ", "Rôle"], ["Field", "Role"]),
            [(["id, name", "Identifiant stable et nom affiché (« Lucien 1 »)."], ["id, name", "Stable identifier and display name (“Lucien 1”)."]),
             (["gender, age, pitch, tone, species", "Critères de recherche : homme, femme, enfant, animal, créature ; âge ; registre ; ton ; espèce pour les animaux et créatures."], ["gender, age, pitch, tone, species", "Search criteria: man, woman, child, animal, creature; age; pitch; tone; species for animals and creatures."]),
             (["recipe, engine", "Description complète en anglais (Qwen3-TTS VoiceDesign) ; moteur : <code>qwen3-voicedesign</code>, <code>qwen3-base</code> (clone), <code>server</code> ou <code>elevenlabs</code>."], ["recipe, engine", "Full English description (Qwen3-TTS VoiceDesign); engine: <code>qwen3-voicedesign</code>, <code>qwen3-base</code> (clone), <code>server</code> or <code>elevenlabs</code>."]),
             (["samples", "Un extrait par langue, indexé par code ISO 639-1. Une langue de plus ne demande aucune migration."], ["samples", "One sample per language, keyed by ISO 639-1 code. One more language needs no migration."]),
             (["refAudio, refText, source", "Voix clonée : extrait de référence, sa transcription exacte, son origine."], ["refAudio, refText, source", "Cloned voice: reference sample, its exact transcript, its origin."]),
             (["character, sourceKind, sourceTitle, tags, added", "Fiche de classement de la bibliothèque des voix clonées : personnage d'origine, type de source (jeu, film, série, autre), titre, étiquettes, date d'ajout."], ["character, sourceKind, sourceTitle, tags, added", "Filing record of the cloned voices library: original character, source type (game, film, series, other), title, tags, date added."]),
             (["remoteModel, remoteVoice", "Voix d'un serveur ou d'ElevenLabs : modèle et nom (ou identifiant) de la voix."], ["remoteModel, remoteVoice", "Server or ElevenLabs voice: model and voice name (or identifier)."])]),
      ("Données", "Data"))

d.add(title(("Modèle", "Model"), ("Personnages, projets, langues", "Characters, projects, languages")) +
      h3(("Character", "Character")) +
      table((["Champ", "Rôle"], ["Field", "Role"]),
            [(["id, key, name, role, notes", "Identité ; <code>key</code> fusionne les imports successifs."], ["id, key, name, role, notes", "Identity; <code>key</code> merges successive imports."]),
             (["lines, altLines", "Répliques d'exemple, et par langue."], ["lines, altLines", "Sample lines, and per language."]),
             (["current", "Voix déjà utilisée par le projet, pour comparer."], ["current", "Voice the project already uses, for comparison."]),
             (["voiceID, style", "Voix choisie et consigne d'émotion."], ["voiceID, style", "Chosen voice and delivery direction."]),
             (["kind, fx, sfx", "Humain, créature ou animal ; effet et cri."], ["kind, fx, sfx", "Human, creature or animal; effect and cry."]),
             (["assigned", "Répliques de la base, attribuées au personnage."], ["assigned", "Lines from the database, assigned to the character."])]) +
      h3(("Project et Lang", "Project and Lang")) +
      text(["Un projet a un nom, une langue principale (<code>lang</code>), une ou deux <code>langs</code>, la langue écoutée (<code>active</code>), un <code>folder</code> et ses personnages. Un projet 1.x est relu en français et anglais. La lecture est tolérante : tout ajout au modèle est facultatif.",
            "<code>Lang</code> est un code ISO 639-1 ouvert. <code>Languages.swift</code> décrit 23 langues et celles de chaque modèle : Qwen3 en a 10, Fish Audio 13, Chatterbox et OmniVoice 23."],
           ["A project has a name, a main language (<code>lang</code>), one or two <code>langs</code>, the listening language (<code>active</code>), a <code>folder</code> and its characters. A 1.x project is read as French and English. Reading is tolerant: every addition to the model is optional.",
            "<code>Lang</code> is an open ISO 639-1 code. <code>Languages.swift</code> describes 23 languages and those of each model: Qwen3 has 10, Fish Audio 13, Chatterbox and OmniVoice 23."]),
      ("Données", "Data"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Moteur et voix", "Engine and voices"),
         ("Un moteur Python isolé, des modèles téléchargés à la demande, une bibliothèque fabriquée une fois.",
          "An isolated Python engine, models downloaded on demand, a library built once."),
         "dev-3.jpg", ("Moteur et voix", "Engine and voices"))

d.add(title(("Moteur", "Engine"), ("Installation et modèles", "Setup and models")) +
      text(["Au premier besoin, l'appli télécharge uv, crée un Python 3.12 privé dans <code>engine/venv</code> et y installe mlx-audio et yt-dlp. Rien n'est installé dans le système. Les modèles viennent de Hugging Face, avec reprise et vérification des fichiers."],
           ["On first need, the app downloads uv, creates a private Python 3.12 in <code>engine/venv</code> and installs mlx-audio and yt-dlp in it. Nothing is installed system-wide. Models come from Hugging Face, with resume and file verification."]) +
      table((["Modèle", "Taille", "Rôle"], ["Model", "Size", "Role"]),
            [(["Qwen3 VoiceDesign 1.7B, 8 bits", "3,1 Go", "Indispensable. Crée une voix d'après sa description."], ["Qwen3 VoiceDesign 1.7B, 8-bit", "3.1 GB", "Essential. Creates a voice from a description."]),
             (["Qwen3 Base 1.7B, bf16", "4,2 Go", "Indispensable. Clone et dit les répliques."], ["Qwen3 Base 1.7B, bf16", "4.2 GB", "Essential. Clones and speaks the lines."]),
             (["Whisper large v3 turbo", "1,6 Go", "Indispensable. Transcrit les extraits à cloner."], ["Whisper large v3 turbo", "1.6 GB", "Essential. Transcribes samples to clone."]),
             (["Fish Audio Drama 3, 4 bits", "22 Go", "Facultatif. Clonage très expressif."], ["Fish Audio Drama 3, 4-bit", "22 GB", "Optional. Very expressive cloning."]),
             (["Chatterbox multilingue v3", "2,7 Go", "Facultatif. Clonage expressif, 23 langues."], ["Chatterbox multilingual v3", "2.7 GB", "Optional. Expressive cloning, 23 languages."]),
             (["OmniVoice 0.6B", "1,3 Go", "Facultatif. Clonage léger, 23 langues."], ["OmniVoice 0.6B", "1.3 GB", "Optional. Light cloning, 23 languages."]),
             (["Stable Audio 3 Small SFX", "3,5 Go", "Facultatif. Cris de créatures."], ["Stable Audio 3 Small SFX", "3.5 GB", "Optional. Creature cries."])]),
      ("Moteur et voix", "Engine and voices"))

d.add(title(("Moteur", "Engine"), ("Matériel et arguments", "Hardware and arguments")) +
      text(["<code>Hardware</code> lit la puce, la mémoire et le disque libre, puis classe le Mac en Léger, Confort ou Studio. Un modèle est proposé sous 50 % de la mémoire, possible jusqu'à 70 %, masqué au-delà."],
           ["<code>Hardware</code> reads the chip, memory and free disk, then rates the Mac as Light, Comfort or Studio. A model is suggested under 50% of memory, possible up to 70%, hidden beyond."]) +
      table((["Famille", "Particularités"], ["Family", "Notes"]),
            [(["Qwen3", "<code>--instruct</code> pour l'émotion ; <code>--ref_audio</code>, <code>--ref_text</code> pour cloner."], ["Qwen3", "<code>--instruct</code> for emotion; <code>--ref_audio</code>, <code>--ref_text</code> to clone."]),
             (["Fish Audio", "Indications en tête (<code>[angry] texte</code>) ; refuse <code>instruct</code>."], ["Fish Audio", "Cues at the start (<code>[angry] text</code>); refuses <code>instruct</code>."]),
             (["Chatterbox", "<code>--exaggeration</code> pour l'intensité."], ["Chatterbox", "<code>--exaggeration</code> for intensity."]),
             (["OmniVoice", "Extrait et texte de référence."], ["OmniVoice", "Reference sample and text."]),
             (["Stable Audio", "<code>mlx_audio.music.generate --caption … --duration 4</code>"], ["Stable Audio", "<code>mlx_audio.music.generate --caption … --duration 4</code>"])]) +
      shot("modeles", ("La page Modèles TTS : indispensables, facultatifs.", "The TTS models page: essential, optional."), width="92mm"),
      ("Moteur et voix", "Engine and voices"))

d.add(title(("Bibliothèque", "Library"), ("Deux rôles de modèle", "Two model roles")) +
      text(["600 recettes construites par combinaison (genre, âge, registre, ton), plus des animaux et des créatures. Chacune est rendue par Qwen3 VoiceDesign dans chaque langue des projets, une langue à la fois, avec pause possible. Une langue déjà calculée n'est jamais refaite. La génération tourne en arrière-plan et reprend seule."],
           ["600 recipes built by combination (gender, age, pitch, tone), plus animals and creatures. Each is rendered by Qwen3 VoiceDesign in each project language, one language at a time, with an optional pause. A language already computed is never redone. Generation runs in the background and resumes by itself."]) +
      cards([("Modèle créateur", "Qwen3 VoiceDesign fabrique toujours la bibliothèque : chaque voix a un timbre fixe, entendu dans ses extraits.", "Creator model", "Qwen3 VoiceDesign always builds the library: each voice has a fixed timbre, heard in its samples."),
             ("Modèle de jeu", "Qwen3 Base, Fish Audio, Chatterbox ou OmniVoice disent les répliques en clonant l'extrait. On en change sans régénérer.", "Acting model", "Qwen3 Base, Fish Audio, Chatterbox or OmniVoice speak the lines by cloning the sample. It can change with no regeneration.")]) +
      h3(("Essais de répliques", "Line tests")) +
      bullets([("<b>Fidèle</b> : timbre exact de l'extrait, sans émotion.", "<b>Faithful</b>: exact timbre of the sample, no emotion."),
               ("<b>Expressive</b> : le modèle de jeu applique l'émotion.", "<b>Expressive</b>: the acting model applies the emotion."),
               ("<b>Comparer</b> : écoute A/B de deux voix.", "<b>Compare</b>: A/B listening of two voices.")]),
      ("Moteur et voix", "Engine and voices"))

d.add(title(("Bibliothèque", "Library"), ("Accent natif, écoute dans toutes les langues", "Native accent, listening in every language")) +
      text(["Pour dire une réplique, mCASTING clone l'extrait de la langue demandée s'il existe. Sinon, pour une langue hors projet, il clone l'extrait de la langue principale avec le premier modèle de jeu installé qui parle cette langue (<code>Languages.actingModel</code>).",
            "Cette écoute à la demande est gardée dans <code>audio/cache/</code>, sous une empreinte FNV-1a du texte, de l'émotion et du modèle (pas de cache en mode Expressive).",
            "Cloner un extrait dans une autre langue garde le timbre et transporte l'accent : cet extrait ne sert qu'en dernier recours. Une recette n'est jamais régénérée pour une nouvelle réplique, car VoiceDesign tire un nouveau timbre à chaque fois."],
           ["To speak a line, mCASTING clones the sample of the requested language if one exists. Otherwise, for a language outside the project, it clones the main-language sample with the first installed acting model that speaks that language (<code>Languages.actingModel</code>).",
            "This on-demand listening is kept in <code>audio/cache/</code>, under an FNV-1a fingerprint of the text, the delivery and the model (no cache in Expressive mode).",
            "Cloning a sample into another language keeps the timbre and carries the accent, so that sample is a last resort. A recipe is never regenerated for a new line, because VoiceDesign draws a new timbre each time."]) +
      note(("Un extrait natif vaut mieux qu'un extrait cloné d'une autre langue : ajouter la langue au projet fait calculer un extrait natif.",
            "A native sample beats one cloned from another language: adding the language to the project computes a native sample.")),
      ("Moteur et voix", "Engine and voices"))

d.add(title(("Clonage", "Cloning"), ("Du fichier à la voix", "From a file to a voice")) +
      steps([("Source : un fichier audio ou vidéo (WAV, MP3, M4A, AIFF, MP4…) ou un lien web (YouTube et autres sites, audio seul, par yt-dlp).", "Source: an audio or video file (WAV, MP3, M4A, AIFF, MP4…) or a web link (YouTube and other sites, audio only, through yt-dlp)."),
             ("Choix d'un extrait de 15 à 25 secondes, 20 par défaut. La langue parlée se règle, ou se détecte à la transcription.", "Choice of a 15 to 25 second excerpt, 20 by default. The spoken language can be set, or is detected during transcription."),
             ("Transcription automatique de l'extrait par Whisper, à l'import, corrigeable. Le nom est prérempli avec celui du fichier.", "Automatic transcription of the excerpt by Whisper, at import, editable. The name is pre-filled with the file's name."),
             ("Case obligatoire : la personne certifie avoir le droit d'utiliser cette voix.", "Mandatory checkbox: the person certifies having the right to use this voice."),
             ("La voix rejoint la bibliothèque avec <code>engine: \"qwen3-base\"</code>, <code>refAudio</code> et <code>refText</code>, et sa fiche dans les voix clonées.", "The voice joins the library with <code>engine: \"qwen3-base\"</code>, <code>refAudio</code> and <code>refText</code>, and its record in the cloned voices.")]) +
      note(("mCASTING ne vérifie pas l'origine des voix. La personne reste responsable des droits sur toute voix clonée ou importée.",
            "mCASTING does not check where voices come from. The person stays responsible for the rights to any cloned or imported voice.")) +
      h3(("Qualité", "Quality")) +
      text(["Le clonage passe par Qwen3-TTS Base en bf16, plus fidèle que le 8 bits, qui reste accepté tant que le bf16 n'est pas téléchargé. En français, le chiffre « un » est envoyé au modèle sous la forme « 1 » pour les voix clonées, qui le lisaient « une ». La durée de génération d'un essai est limitée.",
            "Le clonage est vérifié en français avec Fish Audio, Chatterbox multilingue, OmniVoice et Qwen3."],
           ["Cloning goes through Qwen3-TTS Base in bf16, more faithful than 8-bit, which is still accepted until the bf16 model is downloaded. In French, the word « un » is sent to the model as « 1 » for cloned voices, which used to read it « une ». The generation time of a test is capped.",
            "Cloning is checked in French with Fish Audio, multilingual Chatterbox, OmniVoice and Qwen3."]),
      ("Moteur et voix", "Engine and voices"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Assistants et voix distantes", "Assistants and remote voices"),
         ("Le guide Premiers pas, les agents IA, les créatures, un serveur de voix du réseau et ElevenLabs.",
          "The Getting Started guide, AI agents, creatures, a network voice server and ElevenLabs."),
         "dev-4.jpg", ("Assistants", "Assistants"), right=True)

d.add(title(("Guide", "Guide"), ("Premiers pas et visite guidée", "Getting Started and guided tour")) +
      text(["Le guide s'ouvre au premier lancement, à chaque nouveau projet et depuis le menu : une question par écran, le choix conseillé déjà sélectionné, « Plus tard » toujours possible. Son avancement est dans <code>setup.json</code>."],
           ["The guide opens on first launch, for each new project and from the menu: one question per screen, the recommended choice preselected, “Later” always available. Its progress is in <code>setup.json</code>."]) +
      table((["Étape", "Ce qui se passe"], ["Step", "What happens"]),
            [(["1. Projet", "Nom, dossier, langues des voix ; ou projet existant."], ["1. Project", "Name, folder, voice languages; or an existing project."]),
             (["2. Préparation", "IA déjà utilisée, IA locale ou description manuelle."], ["2. Preparation", "AI already used, local AI or manual description."]),
             (["3. Dialogues", "Import JSON, CSV ou texte ; analyse par IA locale."], ["3. Dialogues", "JSON, CSV or text import; local AI analysis."]),
             (["4. Voix", "Sur ce Mac, sur un autre ordinateur ou en ligne."], ["4. Voices", "On this Mac, on another computer or online."]),
             (["5. Écoute", "Modèles cochés, mêmes répliques, choix du modèle de jeu."], ["5. Listening", "Ticked models, same lines, choice of the acting model."]),
             (["Créatures", "Seulement s'il y a des créatures ou des animaux."], ["Creatures", "Only if there are creatures or animals."]),
             (["6. Bibliothèque", "Génération des 600 voix en arrière-plan."], ["6. Library", "Generation of the 600 voices in the background."])]) +
      text(["Les étapes s'adaptent au mode choisi (serveur réseau, service en ligne, projet rapide)."],
           ["Steps adapt to the chosen mode (network server, online service, quick project)."]) +
      note(("Depuis la 2.7.0, une visite guidée de 10 étapes (<code>Tour.swift</code>) éclaire une zone à la fois. Elle se lance au premier lancement, jamais en édition de développement, et depuis le menu Aide ou les Réglages.",
            "Since 2.7.0, a 10-step guided tour (<code>Tour.swift</code>) lights one area at a time. It starts on first launch, never in the development edition, and from the Help menu or Settings.")),
      ("Assistants", "Assistants"))

d.add(title(("Agents", "Agents"), ("Skill et MCP dans les agents", "Skill and MCP in agents")) +
      text(["L'assistant IA travaille sur du texte : il lit le projet, décrit les personnages, prépare les répliques. Le modèle de voix produit l'audio. <code>AgentInstaller</code> installe le skill et déclare le serveur MCP :"],
           ["The AI assistant works on text: it reads the project, describes the characters, prepares the lines. The voice model produces the audio. <code>AgentInstaller</code> installs the skill and declares the MCP server:"]) +
      table((["Agent", "Skill", "Serveur MCP"], ["Agent", "Skill", "MCP server"]),
            [(["Claude Code", "<code>~/.claude/skills/mcasting/</code>", "<code>claude mcp add --scope user</code>"], ["Claude Code", "<code>~/.claude/skills/mcasting/</code>", "<code>claude mcp add --scope user</code>"]),
             (["Codex", "<code>~/.codex/skills/mcasting/</code>", "<code>config.toml</code>, section <code>[mcp_servers.mcasting]</code>"], ["Codex", "<code>~/.codex/skills/mcasting/</code>", "<code>config.toml</code>, <code>[mcp_servers.mcasting]</code> section"]),
             (["Cursor", "-", "<code>~/.cursor/mcp.json</code>"], ["Cursor", "-", "<code>~/.cursor/mcp.json</code>"]),
             (["Claude Desktop", "-", "<code>claude_desktop_config.json</code>"], ["Claude Desktop", "-", "<code>claude_desktop_config.json</code>"])]) +
      text(["Chaque fichier de configuration est sauvegardé avant modification (<code>.mcasting-backup-&lt;date&gt;</code>), les entrées existantes sont conservées et une confirmation est demandée. <code>MCASTING_AGENT_HOME</code> redirige l'installation vers un dossier d'essai."],
           ["Each configuration file is backed up before any change (<code>.mcasting-backup-&lt;date&gt;</code>), existing entries are kept and a confirmation is asked. <code>MCASTING_AGENT_HOME</code> redirects the installation to a test folder."]) +
      h3(("Le skill mcasting", "The mcasting skill")) +
      text(["Livré dans l'appli en anglais, il apprend à l'agent à structurer un projet : un personnage par voix, un rôle qui dit comment il doit sonner, le type (humain, créature, animal), 5 à 20 répliques variées par langue. Puis il décrit l'import par MCP, le casting laissé à la personne et la génération à partir de <code>casting.json</code>."],
           ["Shipped in the app in English, it teaches the agent how to structure a project: one character per voice, a role saying how it should sound, the type (human, creature, animal), 5 to 20 varied lines per language. It then covers the MCP import, the casting left to the person and generation from <code>casting.json</code>."]),
      ("Assistants", "Assistants"))

d.add(title(("Agents", "Agents"), ("Analyse par une IA locale", "Analysis by a local AI")) +
      text(["<code>DialogueAnalyzer</code> complète les personnages avec un modèle de texte qui tourne sur le Mac, sans rien envoyer sur Internet."],
           ["<code>DialogueAnalyzer</code> completes the characters with a text model running on the Mac, sending nothing over the Internet."]) +
      bullets([("Découverte par <code>/v1/models</code> : Ollama (<code>127.0.0.1:11434</code>), LM Studio (<code>127.0.0.1:1234</code>) ou <code>MCASTING_LLM_BASE</code>. Les modèles audio sont écartés.", "Discovery through <code>/v1/models</code>: Ollama (<code>127.0.0.1:11434</code>), LM Studio (<code>127.0.0.1:1234</code>) or <code>MCASTING_LLM_BASE</code>. Audio models are discarded."),
               ("Modèle conseillé : un modèle d'instructions récent (Qwen3, Qwen2.5, Mistral, Llama, Gemma).", "Suggested model: a recent instruction model (Qwen3, Qwen2.5, Mistral, Llama, Gemma)."),
               ("Analyse par lots de 12 personnages : genre, âge, type et une phrase de description de voix.", "Analysis in batches of 12 characters: gender, age, type and one sentence describing the voice."),
               ("Les réponses JSON sont lues avec tolérance. Le résultat complète le rôle ou les notes, et le casting déjà fait n'est jamais touché.", "JSON answers are read with tolerance. The result completes the role or the notes, and casting already done is never touched.")]) +
      h3(("Imports simples", "Simple imports")) +
      text(["Un CSV (personnage ; réplique ; langue, séparateur point-virgule, tabulation ou virgule, en-tête ignoré) et un texte « NOM : réplique » (les noms en capitales sont remis en forme) sont convertis au format <code>mcasting-project/1</code>."],
           ["A CSV (character; line; language, with a semicolon, tab or comma separator, header ignored) and a text of “NAME: line” (names in capitals are reformatted) are converted to the <code>mcasting-project/1</code> format."]),
      ("Assistants", "Assistants"))

d.add(title(("Créatures", "Creatures"), ("Animaux, monstres, bruitages", "Animals, monsters, sound effects")) +
      text(["Un personnage de type <code>creature</code> ou <code>animal</code>, fourni par l'import ou déduit de son nom et de son rôle, reçoit un traitement dédié."],
           ["A character of type <code>creature</code> or <code>animal</code>, supplied by the import or deduced from its name and role, gets dedicated handling."]) +
      bullets([("<b>Voix suggérées</b> : trois voix de la bibliothèque, choisies d'après l'espèce reconnue (dragon, troll, gobelin, fantôme, robot, chat…) et l'humeur décrite.", "<b>Suggested voices</b>: three library voices, chosen from the recognised species (dragon, troll, goblin, ghost, robot, cat…) and the mood described."),
               ("<b>Effets de voix</b> (<code>CreatureFX</code>) : trois préréglages par famille (gros, petit, spectral, mécanique, intermédiaire), rendus hors ligne par AVAudioEngine : hauteur, vitesse, distorsion, réverbération, écho.", "<b>Voice effects</b> (<code>CreatureFX</code>): three presets per family (big, small, spectral, mechanical, in-between), rendered offline by AVAudioEngine: pitch, speed, distortion, reverb, echo."),
               ("<b>Cris</b> : bruitage sans paroles généré par Stable Audio 3 Small SFX, à rejouer ou à refaire avec une autre graine.", "<b>Cries</b>: wordless sound effect generated by Stable Audio 3 Small SFX, to replay or redo with another seed."),
               ("Chaque effet a son équivalent ffmpeg, écrit dans <code>casting.json</code> (<code>fx_ffmpeg</code>), pour que les répliques définitives sonnent comme le choix fait.", "Each effect has its ffmpeg equivalent, written to <code>casting.json</code> (<code>fx_ffmpeg</code>), so the final lines sound like the choice made.")]),
      ("Assistants", "Assistants"))

d.add(title(("Voix distantes", "Remote voices"), ("Serveur du réseau et ElevenLabs", "Network server and ElevenLabs")) +
      h3(("Serveur du réseau (VoiceServer)", "Network server (VoiceServer)")) +
      text(["Tout serveur compatible avec l'API de synthèse d'OpenAI : <code>mlx-audio server</code>, LocalAI, Kokoro-FastAPI. La clé, facultative, va dans le Trousseau. Si le serveur a un modèle VoiceDesign, les 600 recettes y sont rendues ; sinon les voix du modèle (les 54 de Kokoro, par exemple) sont importées avec un extrait par langue, sous l'identifiant <code>srv-&lt;hôte&gt;-&lt;voix&gt;</code>. Le mode Fidèle reste sur le Mac : ces serveurs ne reçoivent pas d'extrait audio."],
           ["Any server compatible with OpenAI's speech API: <code>mlx-audio server</code>, LocalAI, Kokoro-FastAPI. The optional key goes into the Keychain. If the server has a VoiceDesign model, the 600 recipes are rendered there; otherwise the model's voices (Kokoro's 54, for example) are imported with one sample per language, under the identifier <code>srv-&lt;host&gt;-&lt;voice&gt;</code>. Faithful mode stays on the Mac: these servers do not receive audio samples."]) +
      h3(("ElevenLabs (payant)", "ElevenLabs (paid)")) +
      text(["Deux appels sont gratuits : le solde du compte et la liste des voix avec leurs extraits (identifiants <code>el-&lt;voice_id&gt;</code>). Le seul appel payant est <code>/v1/text-to-speech/{id}</code> avec <code>eleven_multilingual_v2</code>. Avant chaque génération, l'appli affiche le nombre de caractères et le coût estimé (environ 0,4 crédit par caractère, mesuré) et attend une confirmation."],
           ["Two calls are free: the account balance and the list of voices with their samples (identifiers <code>el-&lt;voice_id&gt;</code>). The only paid call is <code>/v1/text-to-speech/{id}</code> with <code>eleven_multilingual_v2</code>. Before each generation, the app shows the character count and the estimated cost (about 0.4 credit per character, measured) and waits for confirmation.",]),
      ("Assistants", "Assistants"))

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.opener("5", ("Échanges et MCP", "Exchange and MCP"),
         ("Trois formats pour entrer et sortir des données, un serveur MCP de 20 outils et une boîte de réception.",
          "Three formats to bring data in and out, a 20-tool MCP server and an inbox."),
         "dev-5.jpg", ("Échanges", "Exchange"))

IMPORT_JSON = """{
  "format": "mcasting-project/1",
  "name": "My game",
  "languages": ["fr", "en"],
  "folder": "/path/to/project",
  "characters": [{
    "id": "hero", "name": "Hero",
    "role": "deadpan young adventurer, calm voice",
    "kind": "human",
    "notes": "accent, relationships…",
    "line_count": 383,
    "lines": {"fr": ["…"], "en": ["…"]},
    "current_voice": {"description": "…", "engine": "…",
                      "samples": [{"file": "/…/sample.mp3", "text": "…"}]}
  }]
}"""
CASTING_JSON = """{
  "format": "mcasting/1", "project": "My game", "lang": "fr", "languages": ["fr", "en"],
  "characters": { "hero": {
    "name": "Hero", "voice_id": "man-adult-medium-1",
    "engine": "qwen3-voicedesign", "recipe": "A French-speaking person…",
    "style": "tired, low energy",
    "samples": {"fr": "/…/lib/….fr.m4a", "en": "/…/lib/….en.m4a"},
    "acting_model": "qwen3-base",
    "lines_alt": {"en": ["…"]},
    "assigned_lines": [{"text": "…", "mode": "inspiration", "source": "…"}],
    "sfx": "/…/sfx/….m4a", "fx": "big.deep", "fx_ffmpeg": "asetrate=…",
    "remote_model": "…", "remote_voice": "…", "server": "http://…"
  }}
}"""
d.add(title(("Import", "Import"), ("mcasting-project/1", "mcasting-project/1")) +
      text(["C'est le format d'entrée, lu par l'appli (Importer un projet…) et par le serveur MCP (<code>import_project</code>). Il se construit à partir des fichiers d'un projet : script, dialogues, fichiers de langue d'un jeu."],
           ["This is the input format, read by the app (Import a project…) and by the MCP server (<code>import_project</code>). It is built from a project's files: script, dialogues, a game's language files."]) +
      wide("<pre>" + esc(IMPORT_JSON) + "</pre>") +
      text(["Réimporter est sans risque : les personnages sont rapprochés par <code>id</code> puis par nom, les nouveaux sont ajoutés, les existants mis à jour, et un casting déjà fait n'est jamais effacé. <code>dry_run</code> permet de prévisualiser. Deux autres entrées existent : un CSV (personnage ; réplique ; langue, séparateur point-virgule, tabulation ou virgule, en-tête ignoré) et un texte « NOM : réplique », tous deux convertis en <code>mcasting-project/1</code>.",
            "La colonne de langue d'un CSV accepte tout code de langue."],
           ["Re-importing is safe: characters are matched by <code>id</code> then by name, new ones are added, existing ones updated, and a casting already done is never erased. <code>dry_run</code> previews the result. Two other inputs exist: a CSV (character; line; language, with a semicolon, tab or comma separator, header ignored) and a text file of “NAME: line”, both converted to <code>mcasting-project/1</code>.",
            "A CSV's language column accepts any language code."]),
      ("Échanges", "Exchange"))

d.add(title(("Sortie", "Output"), ("casting.json (mcasting/1)", "casting.json (mcasting/1)")) +
      wide("<pre>" + esc(CASTING_JSON) + "</pre>") +
      table((["Champ", "Usage par l'agent ou le script"], ["Field", "Use by the agent or script"]),
            [(["samples + acting_model", "Dire chaque réplique en clonant l'extrait de sa langue avec le modèle de jeu."], ["samples + acting_model", "Speak each line by cloning the sample of its language with the acting model."]),
             (["ref_audio, ref_text", "Voix clonée : extrait et transcription."], ["ref_audio, ref_text", "Cloned voice: sample and transcript."]),
             (["assigned_lines", "Répliques de la base : texte, origine, mode (<code>inspiration</code> ou <code>original</code>)."], ["assigned_lines", "Database lines: text, origin, mode (<code>inspiration</code> or <code>original</code>)."]),
             (["engine: \"server\"", "<code>POST /v1/audio/speech</code> avec <code>remote_model</code>, <code>remote_voice</code>."], ["engine: \"server\"", "<code>POST /v1/audio/speech</code> with <code>remote_model</code>, <code>remote_voice</code>."]),
             (["engine: \"elevenlabs\"", "Payant : annoncer les caractères, obtenir l'accord."], ["engine: \"elevenlabs\"", "Paid: state the characters, get approval."]),
             (["fx_ffmpeg", "<code>ffmpeg -i ligne.wav -af \"…\" sortie.wav</code>."], ["fx_ffmpeg", "<code>ffmpeg -i line.wav -af \"…\" out.wav</code>."])]),
      ("Échanges", "Exchange"))

d.add(title(("MCP", "MCP"), ("Le serveur mcasting-mcp", "The mcasting-mcp server")) +
      text(["<code>mcasting-mcp</code> est un exécutable JSON-RPC sur stdio, livré dans <code>mCASTING.app/Contents/MacOS/</code>, qui partage le code Core et les données de l'appli. Réglages, serveur MCP, affiche la commande de déclaration, valable pour tous les projets (<code>--scope user</code>). Il expose aussi la ressource <code>mcasting://import-guide</code> et l'invite <code>import_project</code>."],
           ["<code>mcasting-mcp</code> is a JSON-RPC executable over stdio, shipped in <code>mCASTING.app/Contents/MacOS/</code>, which shares the Core code and the app's data. Settings, MCP server, shows the declaration command, valid for all projects (<code>--scope user</code>). It also exposes the <code>mcasting://import-guide</code> resource and the <code>import_project</code> prompt."]) +
      shot("reglages", ("Réglages, serveur MCP : commande et liste des 20 outils.", "Settings, MCP server: command and list of the 20 tools.")),
      ("Échanges", "Exchange"))

d.add(title(("MCP", "MCP"), ("Les 20 outils", "The 20 tools")) +
      table((["Outil", "Rôle"], ["Tool", "Role"]),
            [(["get_import_guide", "Format d'import et méthode pour le construire."], ["get_import_guide", "Import format and how to build it."]),
             (["import_project, export_project", "Importer ou mettre à jour un projet (<code>dry_run</code>, <code>mode</code>) ; l'exporter."], ["import_project, export_project", "Import or update a project (<code>dry_run</code>, <code>mode</code>); export it."]),
             (["list_languages", "Langues possibles, langues d'écoute, langues de chaque projet."], ["list_languages", "Possible languages, listening languages, each project's languages."]),
             (["list_projects, create_project, set_project_languages", "Lister, créer un projet, changer ses langues."], ["list_projects, create_project, set_project_languages", "List, create a project, change its languages."]),
             (["add_characters, list_characters", "Ajouter des personnages ; les lister avec leur voix."], ["add_characters, list_characters", "Add characters; list them with their voice."]),
             (["search_voices", "Chercher par genre, âge, ton, espèce, texte, langue ; pour les clones, par source, personnage, étiquettes."], ["search_voices", "Search by gender, age, tone, species, text, language; for clones, by source, character, tags."]),
             (["update_voice", "Modifier la fiche d'une voix, clonée notamment."], ["update_voice", "Edit a voice's record, a cloned one in particular."]),
             (["preview_voice", "Faire dire une réplique par une voix dans toute langue d'écoute (local, lent, mis en cache)."], ["preview_voice", "Have a voice speak a line in any listening language (local, slow, cached)."]),
             (["set_casting, unset_casting", "Proposer une voix et une émotion pour un personnage ; la retirer."], ["set_casting, unset_casting", "Propose a voice and a delivery for a character; remove it."]),
             (["write_casting", "Écrire <code>casting.json</code> dans le dossier du projet."], ["write_casting", "Write <code>casting.json</code> into the project folder."])]),
      ("Échanges", "Exchange"))

d.add(title(("MCP", "MCP"), ("Les outils de la base de répliques", "The line database tools")) +
      table((["Outil", "Rôle"], ["Tool", "Role"]),
            [(["list_line_sources", "Lister les sources de répliques (jeu, film, série, autre)."], ["list_line_sources", "List the line sources (game, film, series, other)."]),
             (["search_lines", "Recherche plein texte, sans accents, avec filtres."], ["search_lines", "Full-text search, accent-insensitive, with filters."]),
             (["get_line", "Lire une réplique."], ["get_line", "Read one line."]),
             (["assign_line", "Attribuer une réplique à un personnage, en mode <code>inspiration</code> ou <code>original</code>."], ["assign_line", "Assign a line to a character, in <code>inspiration</code> or <code>original</code> mode."]),
             (["unassign_line", "Retirer l'attribution."], ["unassign_line", "Remove the assignment."])]) +
      note(("Les appels reçus sont listés dans le journal des Réglages. Un agent peut ainsi enchaîner : créer le projet, ajouter les personnages, chercher des voix, les écouter, proposer un casting, écrire <code>casting.json</code>, et la personne valide à l'oreille.",
            "Calls received are listed in the Settings log. An agent can chain: create the project, add the characters, search voices, listen to them, propose a casting, write <code>casting.json</code>, and the person validates by ear.")),
      ("Échanges", "Exchange"))

d.add(title(("Répliques", "Lines"), ("Base de répliques et boîte de réception", "Line database and inbox")) +
      text(["La base de répliques (<code>lines.sqlite</code>, SQLite fourni par macOS, recherche plein texte FTS5 sans accents) reçoit les répliques d'autres outils : mTALKIE envoie celles d'un jeu avec leur texte, leur personnage et leur audio. Tout outil peut déposer un <b>paquet</b>, un dossier, dans <code>Inbox/</code>. mCASTING l'importe tout seul (appli ouverte, ou au prochain appel MCP), puis le supprime. Un paquet invalide va dans <code>Inbox/failed/</code> avec un fichier <code>error.txt</code>. Pour qu'un paquet ne soit jamais lu à moitié écrit, on le crée sous un nom qui commence par un point, puis on le renomme."],
           ["The line database (<code>lines.sqlite</code>, SQLite provided by macOS, accent-insensitive FTS5 full-text search) receives lines from other tools: mTALKIE sends a game's lines with their text, character and audio. Any tool can drop a <b>package</b>, a folder, into <code>Inbox/</code>. mCASTING imports it by itself (app open, or at the next MCP call), then deletes it. An invalid package goes to <code>Inbox/failed/</code> with an <code>error.txt</code> file. So that a package is never read half-written, create it under a name starting with a dot, then rename it."]) +
      table((["Paquet", "Contenu du manifest.json"], ["Package", "manifest.json content"]),
            [(["kind: \"voice\"", "Une voix à cloner : <code>voice.name</code>, <code>character</code>, <code>lang</code>, <code>gender</code>, <code>tags</code>, <code>audio</code> (15 à 25 s, converti en mono 24 kHz) et <code>text</code>, la transcription exacte. Renvoyer le même nom depuis la même source remplace la voix."], ["kind: \"voice\"", "A voice to clone: <code>voice.name</code>, <code>character</code>, <code>lang</code>, <code>gender</code>, <code>tags</code>, <code>audio</code> (15 to 25 s, converted to mono 24 kHz) and <code>text</code>, the exact transcript. Sending the same name from the same source replaces the voice."]),
             (["kind: \"lines\"", "Des répliques : <code>key</code>, <code>text</code>, <code>character</code>, <code>lang</code>, <code>duration</code>, <code>tags</code>, <code>audio</code>. Seuls <code>text</code> ou <code>audio</code> sont obligatoires. Renvoyer les répliques d'une source déjà connue remplace toutes les siennes."], ["kind: \"lines\"", "Lines: <code>key</code>, <code>text</code>, <code>character</code>, <code>lang</code>, <code>duration</code>, <code>tags</code>, <code>audio</code>. Only <code>text</code> or <code>audio</code> is required. Sending lines for a source already known replaces all of its lines."]),
             (["source", "<code>kind</code> : jeu, film, série ou autre ; <code>title</code> ; <code>id</code>."], ["source", "<code>kind</code>: game, film, series or other; <code>title</code>; <code>id</code>."])]) +
      note(("Répliques et voix d'acteurs sont protégées : essais privés seulement. Le mode <code>inspiration</code> réécrit avant tout usage public.",
            "Lines and actors' voices are copyrighted: private tests only. The <code>inspiration</code> mode rewrites before any public use.")),
      ("Échanges", "Exchange"))

# 6 -------------------------------------------------------------------------------------------------------------------------------
d.opener("6", ("Compiler, tester, publier", "Build, test, release"),
         ("Un script de compilation, une release notarisée et l'historique de chaque version.",
          "A build script, a notarized release and the history of every version."),
         "dev-6.jpg", ("Publication", "Release"), right=True)

d.add(title(("Publication", "Release"), ("Compilation et mise à jour", "Build and update")) +
      wide("<pre>" + esc("""./build_app.sh          # build, sign and install the app
DEV=1 ./build_app.sh    # development edition (separate identifier and data)
./release.sh "notes"    # Apple notarization, zip, tag and GitHub release""") + "</pre>") +
      text(["<code>build_app.sh</code> compile deux exécutables avec swiftc (l'appli et <code>mcasting-mcp</code>, cible <code>arm64-apple-macos15</code>), copie les ressources et le skill, puis signe avec un certificat stable pour que macOS garde les autorisations d'un build à l'autre.",
            "<code>release.sh</code> refuse de publier si des modifications ne sont pas commitées ou si la version existe déjà. La version vient de <code>CFBundleShortVersionString</code>.",
            "<b>Mise à jour automatique</b> : recherche quotidienne dans les releases GitHub, vérification de la signature Developer ID, remplacement puis relance, jamais pendant un calcul. Les Réglages offrent la case d'installation automatique et un bouton de recherche manuelle."],
           ["<code>build_app.sh</code> builds two executables with swiftc (the app and <code>mcasting-mcp</code>, target <code>arm64-apple-macos15</code>), copies the resources and the skill, then signs with a stable certificate so macOS keeps its permissions from one build to the next.",
            "<code>release.sh</code> refuses to publish if changes are uncommitted or the version already exists. The version comes from <code>CFBundleShortVersionString</code>.",
            "<b>Automatic update</b>: daily check of the GitHub releases, Developer ID signature verification, replacement then relaunch, never during a computation. Settings offer the automatic install checkbox and a manual check button."]),
      ("Publication", "Release"))

d.add(title(("Essais", "Tests"), ("Vérifié, limites, sécurité", "Checked, limits, safety")) +
      h3(("Vérifié", "Checked")) +
      bullets([("Clonage en français avec Fish Audio, Chatterbox, OmniVoice et Qwen3.", "Cloning in French with Fish Audio, Chatterbox, OmniVoice and Qwen3."),
               ("Écoute comparée, cris de créatures, voix suggérées, effets et filtres ffmpeg.", "Compared listening, creature cries, suggested voices, effects and ffmpeg filters."),
               ("Installation dans les quatre agents, dans un dossier d'essai, avec sauvegardes.", "Installation in the four agents, in a test folder, with backups."),
               ("Serveur réseau : voix créée d'après sa description, 54 voix Kokoro, réplique française.", "Network server: voice created from its description, 54 Kokoro voices, French line."),
               ("ElevenLabs : appels gratuits (solde, import de 38 voix).", "ElevenLabs: free calls (balance, import of 38 voices).")]) +
      h3(("Limites", "Limits")) +
      bullets([("Génération payante d'ElevenLabs non lancée, pour ne dépenser aucun crédit. Ollama et LM Studio réels non plus.", "Paid ElevenLabs generation not run, to spend no credit. Real Ollama and LM Studio not run either."),
               ("Le clonage reste local. Fish Audio Drama 3 pèse 22 Go et sa licence demande une mention en usage commercial.", "Cloning stays local. Fish Audio Drama 3 weighs 22 GB and its license requires a credit for commercial use.")]) +
      h3(("Règles de sécurité", "Safety rules")) +
      bullets([("Aucun secret dans les fichiers ni dans le dépôt.", "No secret in files or in the repository."),
               ("Aucune dépense sans confirmation chiffrée.", "No spending without a priced confirmation."),
               ("Toute modification de la configuration d'un autre logiciel est sauvegardée et confirmée.", "Any change to another program's configuration is backed up and confirmed.")]),
      ("Publication", "Release"))

d.add(title(("Historique", "History"), ("De la 1.0 à la 2.7.3", "From 1.0 to 2.7.3")) +
      table((["Version", "Contenu"], ["Version", "Content"]),
            [(["1.0 à 1.2", "Première version : 600 recettes, clonage, casting par projet, serveur MCP, import de projets, favoris, comparaison A/B."], ["1.0 to 1.2", "First release: 600 recipes, cloning, casting per project, MCP server, project import, favorites, A/B comparison."]),
             (["1.3 à 1.6", "Accent natif, guide Premiers pas, modèles de jeu, cris de créatures, agents, IA locale, imports CSV et texte, serveur réseau, ElevenLabs."], ["1.3 to 1.6", "Native accent, Getting Started guide, acting models, creature cries, agents, local AI, CSV and text imports, network server, ElevenLabs."]),
             (["2.0", "Une ou deux langues par projet parmi 10, écoute dans 23 langues, import, <code>casting.json</code> et MCP multilingues."], ["2.0", "One or two languages per project out of 10, listening in 23 languages, multilingual import, <code>casting.json</code> and MCP."]),
             (["2.1 à 2.2", "Clonage par glisser-déposer, transcription automatique, « Réplique du perso », clonage plus fidèle (Qwen3 Base bf16)."], ["2.1 to 2.2", "Drag-and-drop cloning, automatic transcription, “Character line”, more faithful cloning (Qwen3 Base bf16)."]),
             (["2.3 à 2.4", "Base de répliques et boîte de réception, bibliothèque des voix clonées, état du calcul dans la barre du haut."], ["2.3 to 2.4", "Line database and inbox, cloned voices library, compute state in the top bar."]),
             (["2.5", "Outil <code>unset_casting</code>, bouton « Sans voix », 20 outils MCP."], ["2.5", "<code>unset_casting</code> tool, “No voice” button, 20 MCP tools."]),
             (["2.6", "Casting plus lisible (liste ou cartes), dossier par projet, icône Dock, barre de menus ou les deux."], ["2.6", "More readable casting (list or cards), folder per project, Dock icon, menu bar or both."]),
             (["2.7", "Visite guidée, accessibilité VoiceOver, modèles indispensables et facultatifs avec Whisper, clair sable de Socle (2.7.3)."], ["2.7", "Guided tour, VoiceOver accessibility, essential and optional models with Whisper, Socle's sand light (2.7.3)."])]),
      ("Publication", "Release"))

d.chapter("7", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mCASTING fait partie du DESKTOP MAC TOOLKIT. Code source et versions notarisées : github.com/starbudweiser/mCASTING, licence MIT. Fourni tel quel, sans garantie : n'utilisez que des voix dont vous avez le droit.",
               "mCASTING is part of the DESKTOP MAC TOOLKIT. Source code and notarized releases: github.com/starbudweiser/mCASTING, MIT license. Provided as is, without warranty: only use voices you have the right to use.") +
      text(["♥ Soutenir le projet : github.com/sponsors/starbudweiser. C'est facultatif et aucune fonction n'en dépend."],
           ["♥ Support the project: github.com/sponsors/starbudweiser. It is optional and no feature depends on it."]) +
      stats([("600", ("recettes de voix", "voice recipes")), ("10", ("langues de projet", "project languages")), ("20", ("outils MCP", "MCP tools")), ("4", ("langues d'interface", "interface languages"))]),
      ("Licence", "License"))
