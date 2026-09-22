# Architectuur & Mappenstructuur - InformaticaBaas

Dit document beschrijft de repository-architectuur, mappenstructuur en standaarden voor alle interactieve leermiddelen en bijbehorende materialen. **Houd deze structuur strikt aan bij het toevoegen of bewerken van inhoud.**

---

## 1. Kernvisie & Uitgangspunten

1. **Standalone Embeds:** 
   Elk `.html` bestand binnen een domeinmap is een **100% zelfstandige, standalone interactieve embed**. 
   * Geen relatieve afhankelijkheden van andere pagina's (behalve lokale JS-runtimes zoals `automaten-fsm.js` die in dezelfde map staan).
   * Klaar om rechtstreeks in Moodle, een ELO of een CMS gekopieerd of ge-iframe'd te worden.
   * Responsive met automatische `postMessage`-hoogtedetectie voor insluiting in iframes.
2. **Modulaire Domeinstructuur:** 
   Inhoud is op het hoogste niveau gegroepeerd per **examenprogramma-domein**.
3. **Vaste Subdirectories per Onderwerp:**
   Elk onderwerp of subdomein bevat altijd de volgende drie vaste submappen:
   * `quizes/`: Bevat alle plaintext quiz-bronbestanden (`quiz-*.txt`) en Moodle XML-vragenlijsten (`.xml`). Zie `STANDAARDEN.md`.
   * `leerdoelen/`: Bevat de leerdoelenoverzichten (`.html`, `.csv`, checklists).
   * `begrippen/`: Bevat de begrippenlijsten en begrippenkaders (`.txt` of `.md`).

---

## 2. De Volledige Mappenstructuur

```text
InformaticaBaas/
├── index.html                                 # Centrale Dashboard Hub (Startportaal voor alle domeinen)
├── STYLE_GUIDE.md                             # Richtlijnen voor UI, typografie, kleuren en embeds
├── ARCHITECTUUR.md                            # Dit document (architectuur & mappenconventies)
├── raw-scss-hfm.scss                          # Styling tokens en SCSS basissysteem
│
├── digitalisering/                            # Domein B1: Binaire Informatie & Data
│   ├── digitalisering-bits-correctie.html     # Standalone embed: Bits, Pariteit & Hamming
│   ├── quizes/                                # Moodle XML's & ODS bestanden
│   ├── leerdoelen/                            # Leerdoeloverzichten
│   └── begrippen/                             # Begrippenlijst B1
│
├── maatschappij-en-informatica/               # Domein F: Maatschappij, Beroepen & AI
│   ├── ai-beroepen-matrix.html                # Standalone embed: AI & Arbeidsmarkt Matrix
│   ├── quizes/                                # Moodle XML's & ODS bestanden
│   ├── leerdoelen/                            # Leerdoeloverzichten
│   └── begrippen/                             # Begrippenlijst F
│
└── grondslagen/                               # Domein B: Grondslagen van Informatica
    ├── index.html                             # Grondslagen portaal (met tab-navigatie & iframes)
    │
    ├── datastructuren/                        # Subdomein B1: Datastructuren & Geheugen
    │   ├── datastructures-array.html
    │   ├── datastructures-binary-tree.html
    │   ├── datastructures-graph.html
    │   ├── datastructures-hashmap.html
    │   ├── datastructures-linked-list.html
    │   ├── datastructures-memory.html
    │   ├── datastructures-queue.html
    │   ├── datastructures-stack.html
    │   ├── datastructures-von-neumann.html
    │   ├── quizes/                            # quiz-datastructuren.txt, moodle-vragen-datastructuren.xml
    │   ├── leerdoelen/                        # leerdoelen-datastructuren.html
    │   └── begrippen/                         # begrippen-datastructuren.txt
    │
    ├── algoritmes/                            # Subdomein B2: Algoritmen & Complexiteit
    │   ├── algoritmes-doolhof.html
    │   ├── algoritmes-getallenraadspel.html
    │   ├── algoritmes-modderdorp.html
    │   ├── algoritmes-rugzakprobleem.html
    │   ├── algoritmes-search-*.html           # (binair, lineair, hashing, bozo)
    │   ├── algoritmes-slimtellen.html
    │   ├── algoritmes-sorteervergelijker*.html
    │   ├── algoritmes-stadsgids-paardensprong.html
    │   ├── algoritmes-tellenmetkaarten.html
    │   ├── algoritmes-zoekvergelijker.html
    │   ├── quizes/                            # quiz-algoritmes.txt & Moodle XML bestanden
    │   ├── leerdoelen/                        # leerdoelen-algoritmes.html, .csv, checklist
    │   └── begrippen/                         # begrippen-algoritmes.txt
    │
    ├── automaten/                             # Subdomein B3: Eindige Automaten
    │   ├── automaten-*.html                   # (lift, thermostaat, bewaker, routes, validators, etc.)
    │   ├── automaten-fsm.js                   # Lokale runtime engine voor FSM visualisatie
    │   ├── quizes/                            # quiz-automaten.txt, moodle-vragen-automaten.xml
    │   ├── leerdoelen/                        # leerdoelen-automaten.html
    │   ├── begrippen/                         # begrippen-automaten.txt
    │   └── bronnen/                           # Les 1 t/m 4 lesbrieven en theorie (PDF's)
    │
    └── grammaticas/                           # Subdomein B4: Formele Talen & Grammatica's
        ├── taal-bnf.html
        ├── taal-classifier.html
        ├── taal-fouten.html
        ├── taal-syntaxis.html
        ├── quizes/                            # Moodle XML's & ODS bestanden
        ├── leerdoelen/                        # leerdoelen-grammaticas.html
        ├── begrippen/                         # begrippen-grammaticas.txt, begrippenkader
        └── bronnen/                           # Les 1 t/m 5 lesbrieven en theorie (PDF's)
```

---

## 3. Regels voor het Toevoegen van Nieuwe Inhoud

### Nieuw Domein Toevoegen
1. Maak een nieuwe directory aan in kebab-case (kleine letters met koppeltekens), bijv. `netwerken-en-security/` of `databases/`.
2. Zorg altijd voor de drie vaste subdirectories: `quizes/`, `leerdoelen/` en `begrippen/`.
3. Voeg een nieuwe representatieve kaart toe aan de centrale hub [index.html](file:///Users/martijn/Documents/_dev/AntiGravity/InformaticaBaas/index.html).

### Nieuw Leermiddel / Embed Toevoegen
1. Plaats het `.html` bestand direct in de bijbehorende domeinmap (of het subdomein onder `grondslagen/`).
2. Zorg dat het bestand voldoet aan [STYLE_GUIDE.md](file:///Users/martijn/Documents/_dev/AntiGravity/InformaticaBaas/STYLE_GUIDE.md):
   * Tailwind CSS en Google Fonts (Inter) via CDN.
   * Auto-resizing script voor nette iframe-insluiting.
   * Geen raw LaTeX-notaties (`$...$`), maar semantische HTML (`<em>n</em>`, `&rarr;`, `<sup>`, `<sub>`).
3. Voeg de eventuele quizvragen toe als plaintext (`quiz-*.txt`) in de bijbehorende `quizes/` map en genereer Moodle XML met `tools/moodle_converter.py` (zie `STANDAARDEN.md`).
   * **Belangrijk Moodle-voorschrift:** Wrap variabelen zoals $n$ altijd in tags (`O(<span>n</span>)` of `O(<i>n</i>)`) om te voorkomen dat Moodle's emoticonfilter `(n)` vervangt door een thumbs-down emoji 👎.
