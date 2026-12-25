# mCASTING: user guide

*Version 2.10.0. Illustrated version: [mCASTING-guide-FR-EN.pdf](pdf/mCASTING-guide-FR-EN.pdf).*

mCASTING lets you pick an AI voice by ear for every character of a game, a video or a voice-over. Voices are made on your Mac.

## Install

You need an Apple silicon Mac (M1 or later) with macOS 15 or later. The three essential models are about 9 GB, the library about 40 MB for two languages.

1. Download the latest version from `github.com/starbudweiser/mCASTING/releases`.
2. Unzip it and move `mCASTING.app` to Applications.
3. Open the app. When first needed, it installs its engine (isolated Python and mlx-audio) in its data folder.

The interface follows the Mac's language: French, English, Spanish or Italian.

## Getting started

The guide opens at first launch and for each new project; you can also open it from the icon's menu. “Later” closes it.

| Step | What you do |
|---|---|
| Project | Name, folder for `casting.json`, one or two languages |
| Preparation | Choose the AI that prepares the project, or none |
| Dialogue | Drop a JSON project, a CSV or a “NAME: line” text |
| Voices | This Mac, another computer of the network or ElevenLabs |
| Listening | Compare the ticked models on your lines (voices on this Mac) |
| Creatures | Only if some characters are not human |
| Library | Start making the voices |

A ten-step guided tour can be replayed from the Help menu or Settings.

## Casting

1. Pick a character on the left.
2. Filter the voices (gender, age, tone, language, favorites, cloned) or search for a word.
3. Listen with ▶. On hover: another language or your own text, the character's line, A / B comparison.
4. Click “Choose”.
5. When everyone is cast, click “Write casting.json” (a project folder is required).

“Faithful” keeps the exact timbre of the sample. “Expressive” applies the chosen delivery, with an approximate timbre. For several characters, select with ⌘ or ⇧, then “Assign at random”.

The **character sheet** edits name, role, notes and lines, and lets you try each line.

**Creatures and animals** get suggested voices, effects and a wordless cry (Stable Audio 3 model, 3.5 GB).

## Voices

- **Library**: 600 voices (150 men, 150 women, 60 children, 120 animals, 120 creatures), with a sample in your projects' languages.
- **Languages**: one or two per project out of 10 (French, English, German, Spanish, Italian, Portuguese, Russian, Chinese, Japanese, Korean). Other languages can be heard when an installed model speaks them, sometimes with a slight accent.
- **Cloning**: an audio or video file, or a web link; a 15 to 25 s excerpt of a single voice; check the transcript; the consent box is required. Only use voices you have the right to use.
- **Cloned voices**: filters, grouping and an editable record (name, character, person cloned, dubbing actor, source, gender, tags), “Replace file…”. Deleting erases the sample and removes the voice from characters.
- **Cache**: the generation screen can clear listens and previews. The library, cloned voices and casting stay.

## Lines

mTALKIE or any other tool can drop lines into the inbox (format: [INBOX.md](INBOX.md)). Search, filter, listen, then assign to a character as “Inspiration” (rewritten) or “Original text” (private tests). “Export…” writes the shown lines as CSV or JSON.

## Projects and agents

The Projects page shows one card per project. Removing a project leaves its folder and `casting.json` alone.

At the Preparation step, “Install in my AIs” adds the skill and the MCP server to Claude Code, Codex, Cursor or Claude Desktop, after confirmation and with a backup of their settings. The command can also be copied from Settings. Then ask: “Import this project into mCASTING.” Import format: [IMPORT.md](IMPORT.md).

## Settings and privacy

Settings: app icon (Dock, menu bar or both), guided tour, library folder, AI models folder, updates (daily check), MCP server.

Your projects and voices are in `~/Library/Application Support/mCASTING/`. The Internet is used for downloads, updates, web links to clone and, if you choose them, a voice server or ElevenLabs. Keys are kept in the Keychain.

## Troubleshooting

- **Slow generation**: one computation at a time, and the first try loads the model.
- **Model missing from the guide**: it needs too much memory; the TTS models screen lists them all.
- **Accent**: add the language to the project to get a native sample.
- **“Write casting.json” greyed out**: choose the project folder.
- **The agent does not see mCASTING**: install the server again, then restart the agent.

MIT license. Starbudweiser and Claude Code (Anthropic).
