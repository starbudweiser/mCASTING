# mCASTING — Documentation

| | Français | English |
|---|---|---|
| Guide de l'utilisateur / User guide (PDF, FR + EN) | [mCASTING-guide-FR-EN.pdf](pdf/mCASTING-guide-FR-EN.pdf) | [mCASTING-guide-FR-EN.pdf](pdf/mCASTING-guide-FR-EN.pdf) |
| Présentation / Overview (PDF, FR + EN) | [mCASTING-presentation-FR-EN.pdf](pdf/mCASTING-presentation-FR-EN.pdf) | [mCASTING-presentation-FR-EN.pdf](pdf/mCASTING-presentation-FR-EN.pdf) |
| Guide en texte / Plain-text guide | [GUIDE_UTILISATEUR.md](GUIDE_UTILISATEUR.md) | [USER_GUIDE_EN.md](USER_GUIDE_EN.md) |
| Documentation complète / Full documentation | [fr/DOCUMENTATION.md](fr/DOCUMENTATION.md) | [en/DOCUMENTATION.md](en/DOCUMENTATION.md) |
| Dossier de développement / Development guide (PDF, FR + EN) | [mCASTING-developpement-FR-EN.pdf](pdf/mCASTING-developpement-FR-EN.pdf) | [mCASTING-developpement-FR-EN.pdf](pdf/mCASTING-developpement-FR-EN.pdf) |
| Interface graphique / User interface (PDF, FR + EN) | [mCASTING-interface-FR-EN.pdf](pdf/mCASTING-interface-FR-EN.pdf) | [mCASTING-interface-FR-EN.pdf](pdf/mCASTING-interface-FR-EN.pdf) |
| Format d'import pour les agents / Import format for agents | [IMPORT.md](IMPORT.md) | [IMPORT.md](IMPORT.md) |

- `img/`: captures `.png` de l'application en mode sombre (2.7.3) et illustrations des PDF ; les `.jpg` anciens servent encore aux fichiers DOCUMENTATION.md / the dark-mode `.png` screenshots (2.7.3) and PDF illustrations; the older `.jpg` files are still used by the DOCUMENTATION.md files.
- `pdf-src/`: sources des PDF, au modèle de Socle (français à gauche, anglais à droite). Pour les régénérer / to rebuild them:

```bash
/Volumes/SKYRIM/TOOLS/DESIGN/Socle/pdf/generer.py docs/pdf-src
```

(Les anciens PDF, un par langue, sont dans `pdf/anciens/`. / The old single-language PDFs are in `pdf/anciens/`.)
