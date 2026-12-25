"""mCASTING, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-developpement.jpg")
d.version, d.date = "2.10.0", ["25 décembre 2026", "December 25, 2026"]
d.cover(("Le casting de voix IA locales pour les jeux, les vidéos et les voix off.",
         "Local AI voice casting for games, videos and voice-overs."))

S = ("En bref", "In short")
d.add(title(("En bref", "In short"), ("Une voix par personnage", "One voice per character")) +
      text(["Vous décrivez les personnages de votre projet, vous écoutez des voix, vous en choisissez une par personnage. mCASTING écrit ensuite <code>casting.json</code> dans le dossier du projet, pour le script ou l'agent qui générera les répliques.",
            "Les voix se fabriquent sur votre Mac avec des modèles ouverts, sans abonnement."],
           ["You describe your project's characters, listen to voices and pick one for each character. mCASTING then writes <code>casting.json</code> into the project folder, for the script or agent that will generate the lines.",
            "Voices are made on your Mac with open models, with no subscription."], lead=True) +
      shot("g-casting", ("Le casting d'un projet de démonstration.", "Casting a demo project."), width="100%"), S)

d.add(title(("Fonctions", "Features"), ("Ce que fait l'appli", "What the app does")) +
      cards([("600 voix", "Hommes, femmes, enfants, animaux et créatures, avec un extrait dans vos langues.", "600 voices", "Men, women, children, animals and creatures, with a sample in your languages."),
             ("Casting par projet", "Une ou deux langues, comparaison A / B, répliques du personnage.", "Casting per project", "One or two languages, A / B comparison, the character's own lines."),
             ("Clonage", "Depuis un fichier ou un lien web, avec une fiche par voix.", "Cloning", "From a file or a web link, with a record per voice."),
             ("Base de répliques", "Recherche, écoute, attribution aux personnages, export CSV ou JSON.", "Line database", "Search, listen, assign to characters, export to CSV or JSON."),
             ("Créatures", "Voix suggérées, effets et cris sans paroles.", "Creatures", "Suggested voices, effects and wordless cries."),
             ("Agents", "Un serveur MCP et un skill pour préparer et livrer le casting.", "Agents", "An MCP server and a skill to prepare and deliver the casting.")]), S)

d.add(title(("Guide", "Guide"), ("Premiers pas", "Getting started")) +
      shot("guide-4", ("Le guide propose des modèles adaptés au Mac.", "The guide suggests models suited to the Mac."), width="100%") +
      text(["Une question par écran, le choix conseillé déjà coché. Les voix peuvent aussi venir d'un serveur du réseau ou, contre des crédits, d'ElevenLabs."],
           ["One question per screen, the recommended choice already ticked. Voices can also come from a network server or, for credits, from ElevenLabs."]), S)

d.add(title(("Créatures", "Creatures"), ("Dragons, gobelins et chats", "Dragons, goblins and cats")) +
      shot("g-creatures", ("Voix proposées et effets.", "Suggested voices and effects."), width="100%") +
      text(["Les personnages non humains ont leurs voix, leurs effets et, si vous le souhaitez, un cri généré."],
           ["Non-human characters get their own voices, effects and, if you wish, a generated cry."]), S)

d.add(title(("Sous le capot", "Under the hood"), ("Confidentialité et exigences", "Privacy and requirements")) +
      table((["Point", "Détail"], ["Point", "Detail"]),
            [(["Matériel", "Mac à puce Apple, macOS 15 ou plus récent"], ["Hardware", "Apple silicon Mac, macOS 15 or later"]),
             (["Modèles indispensables", "Environ 9 Go, téléchargés depuis Hugging Face"], ["Essential models", "About 9 GB, downloaded from Hugging Face"]),
             (["Données", "Sur le Mac. Rien ne part en ligne sans un choix de votre part (lien, serveur, ElevenLabs), hors téléchargements et mises à jour."], ["Data", "On the Mac. Nothing goes online unless you choose it (link, server, ElevenLabs), apart from downloads and updates."]),
             (["Calcul", "Une seule génération à la fois"], ["Computation", "One generation at a time"]),
             (["Interface", "Français, anglais, espagnol, italien"], ["Interface", "French, English, Spanish, Italian"]),
             (["Licence", "MIT, code ouvert"], ["License", "MIT, open source"])]) +
      identity("mCASTING fait partie du DESKTOP MAC TOOLKIT.", "mCASTING is part of the DESKTOP MAC TOOLKIT.") +
      text(["<code>github.com/starbudweiser/mCASTING</code>. N'utilisez que des voix dont vous avez le droit."],
           ["<code>github.com/starbudweiser/mCASTING</code>. Only use voices you have the right to use."]), S)
