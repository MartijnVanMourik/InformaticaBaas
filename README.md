# 💻 InformaticaBaas

> **Interactieve werkvormen, visuele simulators en Moodle-toetsmaterialen voor het examenprogramma Informatica (Havo & Vwo).**

Welkom bij de centrale repository van **InformaticaBaas**. Deze repository bevat een rijke verzameling van moderne, standalone interactieve HTML5-leermiddelen, lesbrieven, begrippenkaders en direct importeerbare Moodle-toetsvragen.

---

## 🚀 Kernkenmerken

- 🧩 **100% Standalone HTML5 Embeds:** Alle interactieve tools en visualizers werken zelfstandig in de browser zonder externe build-stappen. Ze kunnen direct via een `<iframe>` of als HTML-broncode in Moodle (of een andere ELO) worden geplaatst.
- 📱 **Moderne UI & Responsive Design:** Gebouwd met Tailwind CSS en Lucide Icons, voorzien van soepele micro-animaties en automatische hoogtedetectie (`postMessage`) voor naadloze insluiting.
- 📂 **Gestructureerd per Examenprogramma-domein:** Elk domein en subdomein beschikt over een vaste mappenstructuur met eigen interactieve tools, toetsen (`quizes/`), leerdoelenoverzichten (`leerdoelen/`) en begrippenlijsten (`begrippen/`).
- 📝 **Moodle XML & ODS Toetsvragen:** Kant-en-klare meerkeuzevragen, begrippen-vragenlijsten en OpenDocument Spreadsheets (`.ods`) die direct geïmporteerd kunnen worden in de Moodle Vragenbank.

---

## 🏛️ Domeinoverzicht

### 1. [Grondslagen](grondslagen/index.html) *(Domein B)*
De fundamentele theoretische concepten van informatica, gebundeld in een overzichtelijke lessenserie-portal:
* **⚡ [Algoritmes](grondslagen/algoritmes/) (B2):** 
  * Zoekalgoritmen (Lineair, Binair, Hashing, Bozo Search)
  * Sorteeralgoritmen (Bubble, Selection, Insertion, QuickSort, Merge Sort)
  * Grafen en netwerken (Doolhof DFS/BFS, Modderdorp Kruskal/Reverse-Delete, Stadsgids Paardensprong)
  * Complexiteit & Heuristiek (Tellen met Kaarten, Slim Tellen Gauss, Getallenraadspel, Rugzakprobleem)
* **🧰 [Datastructuren & Geheugen](grondslagen/datastructuren/) (B2):** 
  * Von Neumann Architectuur & RAM-geheugen (24-byte celraster)
  * Arrays, Stacks (LIFO), Queues (FIFO), Linked Lists (Chaining)
  * Binaire Zoekbomen (BST), Hash Maps en Grafen
* **🔄 [Automaten](grondslagen/automaten/) (B3):** 
  * Deterministische (DFA) en Niet-deterministische (NFA) eindige automaten
  * Generators & Validators (Kentekens, IBAN, Postcodes)
  * FSM Designer, Thermostaat, Spoorwegen Nooddienstregeling, Bewaker- en Liftautomaat
  * Beperkingen van FSM's (waarom een FSM geen HTML kan parsen zonder stack)
* **🔤 [Grammatica's & Talen](grondslagen/grammaticas/) (B4):** 
  * Syntaxis vs. Semantiek en Foutopsporing
  * Backus-Naur Form (BNF) syntaxisbomen en expressies
  * Programmeertaal-classificatie (imperatief vs. declaratief, formele vs. natuurlijke talen)

### 2. [Maatschappij & Informatica](maatschappij-en-informatica/ai-beroepen-matrix.html) *(Domein F)*
* **🤖 AI & Arbeidsmarkt Beroepenmatrix:** Een interactieve visualizer waarin leerlingen onderzoeken hoe kunstmatige intelligentie, automatisering en generatieve modellen de taken, competenties en toekomst van uiteenlopende beroepen beïnvloeden.

### 3. [Digitalisering](digitalisering/digitalisering-bits-correctie.html) *(Domein B1)*
* **0️⃣1️⃣ Bits, Bytes & Foutcorrectie:** Een simulator die demonstreert hoe binaire gegevens worden opgeslagen, hoe transmissiefouten ontstaan en hoe pariteitsbits en Hamming-codes worden gebruikt voor foutdetectie en foutcorrectie.

---

## 📁 Repository Mappenstructuur

Elk domein volgt een gestandaardiseerde, voorspelbare indeling:

```text
InformaticaBaas/
├── index.html                                 # Centrale Dashboard Hub (Startportaal)
├── ARCHITECTUUR.md                            # Architectuur- en ontwikkelrichtlijnen
├── STYLE_GUIDE.md                             # UI, typografie, kleuren en HTML-richtlijnen
├── raw-scss-hfm.scss                          # Stijl-tokens & SCSS bronnen
│
├── digitalisering/                            # Domein B1 (Bits & Bytes)
│   ├── digitalisering-bits-correctie.html
│   ├── quizes/                                # Moodle XML's & ODS
│   ├── leerdoelen/                            # Leerdoelenoverzichten
│   └── begrippen/                             # Begrippenkaders
│
├── maatschappij-en-informatica/               # Domein F (AI & Maatschappij)
│   ├── ai-beroepen-matrix.html
│   ├── quizes/
│   ├── leerdoelen/
│   └── begrippen/
│
└── grondslagen/                               # Domein B (Grondslagen Portaal)
    ├── index.html                             # Interactief portaal voor de grondslagen-lessen
    ├── datastructuren/                        # Subdomein B1: Datastructuren & Geheugen
    ├── algoritmes/                            # Subdomein B2: Algoritmen
    ├── automaten/                             # Subdomein B3: Eindige Automaten
    └── grammaticas/                           # Subdomein B4: Formele Grammatica's
```

> **Meer weten over de architectuur?** Raadpleeg [ARCHITECTUUR.md](ARCHITECTUUR.md) voor richtlijnen bij het toevoegen van nieuwe domeinen of interactieve componenten.

---

## 🖥️ Lokale Weergave & Gebruik

Je hebt geen Node.js, bundlers of lokale webservers nodig om de interactieve materialen te bekijken:

1. Clone of download deze repository:
   ```bash
   git clone https://github.com/jouw-gebruikersnaam/InformaticaBaas.git
   cd InformaticaBaas
   ```
2. Dubbelklik simpelweg op `index.html` in de hoofdmap om het **Centrale Dashboard Portaal** in je favoriete browser te openen.
3. Vanuit het dashboard navigeer je direct naar het **Grondslagen Portaal** of naar de specifieke werkvormen.

---

## 🎓 Insluiten in Moodle

Alle leermiddelen zijn ontworpen om moeiteloos geïntegreerd te worden in Moodle:

### 1. Interactieve Embeds (Pagina / Label)
Kopieer de broncode van een `.html` bestand of sluit het bestand in via een iframe binnen een Moodle-activiteit:
```html
<iframe src="https://jouw-domein.nl/pad/naar/bestand.html" 
        style="width: 100%; border: none; min-height: 700px;" 
        allow="fullscreen">
</iframe>
```
*Alle embeds sturen via `window.parent.postMessage` automatisch hun werkelijke hoogte door, zodat het iframe op de hostpagina automatisch meeschaalt.*

### 2. Toetsvragen Importeren
1. Ga in je Moodle-cursus naar **Cursusbeheer &rarr; Vragenbank &rarr; Importeer**.
2. Kies het bestandsformaat **Moodle XML-indeling**.
3. Sleep het gewenste `.xml` bestand uit een van de `quizes/` submappen naar het uploadvak en klik op **Importeer**.

---

## 🎨 Stijl- en Ontwerpstandaarden

Alle componenten voldoen aan de specificaties uit [STYLE_GUIDE.md](STYLE_GUIDE.md):
- **Schone koppen:** Geen storende emoji's in hoofdtitels (`<h2>`).
- **Geen raw LaTeX:** Wiskundige symbolen en variabelen worden weergegeven via semantische HTML (`<em>n</em>`, `&rarr;`, `O(<span>n</span>)`) om rendering-fouten en Moodle-emoticonconflicten te voorkomen.
- **Toegankelijkheid & Contrast:** Hoge contrastverhoudingen (WCAG AA), ondersteuning voor toetsenbordnavigatie en duidelijke visuele feedback states.

---

## 📄 Licentie

Ontwikkeld voor gebruik in het voortgezet onderwijs (Havo/Vwo Informatica). Vrij te gebruiken en aan te passen voor educatieve doeleinden.
