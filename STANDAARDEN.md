# Specificaties & Standaarden Bronmateriaal

Dit document beschrijft de standaarden en formaten voor alle educatieve bronmaterialen binnen het project **InformaticaBaas**: **quizzen**, **begrippen** en **leerdoelen**.

---

## 💡 Filosofie: Plaintext als *Single Source of Truth*

Voorheen werden vragen deels bijgehouden in OpenDocument Spreadsheets (`.ods`) en geconverteerd naar Moodle XML. 

### Zijn de `.ods`-bestanden nog nodig?
**Kort antwoord: Nee, ze zijn niet meer nodig.**
* **Moodle importeert XML:** Moodle importeert direct het **Moodle XML-formaat** (`.xml`) via de Vragenbank (*Question Bank -> Import*). Moodle heeft standaard geen native import voor `.ods` spreadsheets.
* **Nadelen van `.ods`:** `.ods`-bestanden zijn binaire zip-archieven met XML. Ze tonen geen leesbare diffs in Git, veroorzaken merge-conflicten en vereisen externe software (zoals LibreOffice Calc of Excel).
* **De kracht van Plaintext (`.txt` & `.csv`):** Door alle vragen, begrippen en doelen als platte tekst te bewaren, kan iedereen in elke editor snel wijzigingen doorvoeren. Met het meegeleverde script `tools/moodle_converter.py` genereer je met één commando direct de geldige Moodle XML-bestanden en HTML-embeds.

---

## 1. Quizzen & Toetsvragen

Elke submodule heeft in de map `quizes/` zowel het **plaintext bronbestand** (`quiz-*.txt`) als het gegenereerde **Moodle exportbestand** (`moodle-vragen-*.xml`).

### A. Plaintext Bronformaat (`quiz-*.txt`)
Het plaintext quizformaat is geoptimaliseerd voor leesbaarheid en snelle bewerking:

```text
========================================================================
                      QUIZ: TITEL VAN DE MODULE
========================================================================

------------------------------------------------------------------------
DEEL 1: ONDERWERP VAN DIT DEEL (AANTAL VRAGEN)
------------------------------------------------------------------------

Vraag 1: Wat is de tijdcomplexiteit van binair zoeken in een gesorteerde lijst van n elementen?
A. O(1)
B. O(log n)
C. O(n)
D. O(n^2)
E. O(2^n)

Correct antwoord: B
Uitleg: Bij binair zoeken wordt de zoekruimte bij elke vergelijking gehalveerd, wat resulteert in een logaritmische tijdcomplexiteit O(log n).
Tags: Algoritmen, Zoekalgoritmen, Complexiteit

------------------------------------------------------------------------
```

#### Regels voor het Plaintext Bronformaat:
1. **Vraag-nummering:** Begin elke vraag met `Vraag [nummer]: [Vraagtekst]`.
2. **Exact 5 Antwoordopties (Standaard):** Elke vraag heeft **verplicht 5 opties (A, B, C, D en E)**: één juist antwoord en vier aannemelijke afleiders. Elke optie begint op een nieuwe regel met een hoofdletter gevolgd door een punt en spatie (`A. `, `B. `, etc.).
3. **Correct antwoord:** Vermeld `Correct antwoord: [Letter]`.
4. **Uitleg (Feedback):** Vermeld optioneel `Uitleg: [Toelichting]`. Dit wordt in Moodle getoond als algemene feedback na het beantwoorden.
5. **Tags:** Vermeld optioneel `Tags: [Tag 1, Tag 2, ...]`.
6. **Scheiding:** Vragen worden van elkaar gescheiden door witregels of koppeltekens (`---`).

---

### B. Moodle XML Specificatie (`moodle-vragen-*.xml`)
Moodle XML is het standaard uitwisselformaat van de Moodle Vragenbank.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<quiz>
  <!-- 1. Categorieaanduiding in de Moodle Vragenbank -->
  <question type="category">
    <category>
      <text>$/top/Algoritmen Zoeken</text>
    </category>
  </question>

  <!-- 2. Meerkeuzevraag -->
  <question type="multichoice">
    <name>
      <text>Algoritmen Zoeken - Tijdcomplexiteit binair zoeken...</text>
    </name>
    <questiontext format="html">
      <text>&lt;p&gt;Wat is de tijdcomplexiteit van binair zoeken in een gesorteerde lijst van &lt;i&gt;n&lt;/i&gt; elementen?&lt;/p&gt;</text>
    </questiontext>
    <generalfeedback format="html">
      <text>&lt;p&gt;Bij binair zoeken wordt de zoekruimte bij elke vergelijking gehalveerd.&lt;/p&gt;</text>
    </generalfeedback>
    <defaultgrade>1.0000000</defaultgrade>
    <penalty>0.3333333</penalty>
    <hidden>0</hidden>
    <single>true</single>
    <shuffleanswers>true</shuffleanswers>
    <answernumbering>abc</answernumbering>

    <!-- Juiste antwoord (fraction="100") -->
    <answer fraction="100" format="html">
      <text>&lt;p&gt;O(log &lt;i&gt;n&lt;/i&gt;)&lt;/p&gt;</text>
    </answer>

    <!-- Foutieve afleiders (fraction="0") -->
    <answer fraction="0" format="html">
      <text>&lt;p&gt;O(1)&lt;/p&gt;</text>
    </answer>
    <answer fraction="0" format="html">
      <text>&lt;p&gt;O(&lt;i&gt;n&lt;/i&gt;)&lt;/p&gt;</text>
    </answer>
    <answer fraction="0" format="html">
      <text>&lt;p&gt;O(&lt;i&gt;n&lt;/i&gt;²)&lt;/p&gt;</text>
    </answer>

    <tags>
      <tag><text>Algoritmen</text></tag>
      <tag><text>Complexiteit</text></tag>
    </tags>
  </question>
</quiz>
```

> [!CAUTION]
> **Moodle Emoticon Filter Waarschuwing:**
> Schrijf in vraagteksten en antwoorden **nooit** de platte tekst `(n)`. Moodle's ingebouwde emoticon-filter vervangt `(n)` automatisch door een thumbs-down emoji 👎.
> **Oplossing:** Schrijf altijd `O(<i>n</i>)` of `O(<span>n</span>)`. Het conversiescript `tools/moodle_converter.py` vangt dit automatisch af!

---

## 2. Begrippenkader & Woordenlijsten

Elke submodule heeft in de map `begrippen/` een bestand `begrippen-[module].txt`.

### A. Plaintext Markdown Tabel (`begrippen-*.txt`)
De begrippen worden gestructureerd als een overzichtelijke Markdown tabel:

```markdown
# Begrippen - Algoritmen (Subdomein B2)

| Begrip | Categorie | Module | Definitie / Beschrijving |
| :--- | :--- | :--- | :--- |
| **Algoritme** | Algoritmen | B2 | Een eindige reeks van eenduidige, geordende en uitvoerbare instructies die stapsgewijs worden uitgevoerd om een probleem op te lossen. |
| **Big-O notatie** | Complexiteit | B2 | Een wiskundige notatie die de theoretische bovengrens (worst-case) van de tijds- of ruimtecomplexiteit beschrijft. |
| **Binair zoeken** | Zoekalgoritmen | B2 | Een snelle zoekmethode in een gesorteerde lijst die bij elke stap de zoekruimte halveert (O(log n)). |
```

#### Voordelen van dit formaat:
- Direct renderbaar op GitHub en in Markdown-viewers.
- Eenvoudig doorzoekbaar in interactieve webembeds via JavaScript (`fetch` of inlined JSON).
- 1-op-1 converteerbaar naar een Moodle Woordenlijst.

---

### B. Moodle Woordenlijst XML (`moodle-woordenlijst-*.xml`)
Voor import in een Moodle Woordenlijst-activiteit (*Glossary -> Import entries*):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<GLOSSARY>
  <INFO>
    <NAME>begrippen-algoritmes</NAME>
    <INTRO>Geconsolideerde begrippenlijst voor informatica.</INTRO>
    <ALLOWDUPLICATEDENTRIES>0</ALLOWDUPLICATEDENTRIES>
    <DISPLAYFORMAT>dictionary</DISPLAYFORMAT>
    <SHOWALPHABET>1</SHOWALPHABET>
    <SHOWALL>1</SHOWALL>
  </INFO>
  <ENTRIES>
    <ENTRY>
      <CONCEPT>Algoritme</CONCEPT>
      <DEFINITION>&lt;p&gt;Een eindige reeks van eenduidige instructies...&lt;/p&gt;</DEFINITION>
      <FORMAT>1</FORMAT>
      <USEDYNALINK>1</USEDYNALINK>
      <CASESENSITIVE>0</CASESENSITIVE>
      <FULLMATCH>1</FULLMATCH>
      <TEACHERENTRY>1</TEACHERENTRY>
    </ENTRY>
  </ENTRIES>
</GLOSSARY>
```
*Wanneer `USEDYNALINK` op 1 staat, linkt Moodle begrippen in forumberichten en lessen automatisch naar deze woordenlijst!*

---

## 3. Leerdoelen

Elke submodule heeft in de map `leerdoelen/` drie varianten:
1. `leerdoelen-*-checklist.txt` (voor snelle zelfevaluatie door leerlingen)
2. `leerdoelen-*.csv` (voor Moodle Competenties import)
3. `leerdoelen-*.html` (standalone HTML voor inbedding in een Moodle-pagina)

---

### A. Plaintext Checklist (`leerdoelen-*-checklist.txt`)
Een ongeformatteerde lijst van actieve beheersingsdoelen:

```text
Ik kan uitleggen wat een algoritme is en beredeneren of een stappenplan correct werkt en binnen eindige tijd stopt.
Ik kan de efficiëntie van algoritmen uitdrukken in Big-O notatie.
Ik kan het verschil in werking en snelheid uitleggen tussen lineair zoeken (O(n)), binair zoeken (O(log n)) en hashing (O(1)).
```

---

### B. Moodle Competenties CSV (`leerdoelen-*.csv`)
Voldoet exact aan de Moodle Competency Framework specificatie:

```csv
idnumber,shortname,description
ALG-01,Algoritme Definitie & Werking,"Ik kan uitleggen wat een algoritme is en beredeneren of een stappenplan voor elke invoer correct werkt en binnen eindige tijd stopt."
ALG-02,Tijdcomplexiteit & Big-O,"Ik kan de efficiëntie van algoritmen uitdrukken in Big-O notatie en bepalen welk algoritme het beste schaalt bij grote hoeveelheden data."
ALG-03,Zoekalgoritmen & Hashing,"Ik kan het verschil in werking en snelheid uitleggen tussen lineair zoeken (O(n)), binair zoeken in gesorteerde data (O(log n)) en direct opzoeken via hashing (O(1))."
```

| Veld | Doel | Voorbeeld |
| :--- | :--- | :--- |
| `idnumber` | Unieke identificatiecode van het leerdoel | `ALG-01`, `DS-02`, `AUT-03` |
| `shortname` | Korte beschrijving voor in dashboards | `Sorteeralgoritmen` |
| `description` | De volledige "Ik kan..." formulering | `Ik kan het verschil in stappen en prestatie demonstreren...` |

---

### C. Standalone Moodle HTML Embed (`leerdoelen-*.html`)
Voldoet aan de Moodle CSS component-standaarden (`c4lv-learningoutcomes`):

```html
<div class="c4lv-learningoutcomes c4l-ordered-list-variant c4l-full-width-variant" aria-label="Leerdoelen">
  <h6 class="c4l-learningoutcomes-title">Leerdoelen Algoritmen</h6>
  <ul class="c4l-learningoutcomes-list">
    <li>Ik kan uitleggen wat een algoritme is en beredeneren of een stappenplan correct werkt.</li>
    <li>Ik kan de efficiëntie van algoritmen uitdrukken in Big-O notatie.</li>
  </ul>
</div>
```

---

## 4. Automatische Synchronisatie met `tools/moodle_converter.py`

In de map `tools/` bevindt zich het automatiseringsscript [moodle_converter.py](file:///Users/martijn/Documents/_dev/AntiGravity/InformaticaBaas/tools/moodle_converter.py).

### Beschikbare commando's:

```bash
# Converteer alles (quizzes naar Moodle XML, begrippen naar woordenlijst XML)
python3 tools/moodle_converter.py --all

# Alleen quizzen converteren
python3 tools/moodle_converter.py --quizzes

# Alleen begrippenlijsten converteren naar Moodle XML
python3 tools/moodle_converter.py --glossaries
```

### Typische Werkwijze voor een Docent:
1. Open het plaintext bestand, bijvoorbeeld [grondslagen/automaten/quizes/quiz-automaten.txt](file:///Users/martijn/Documents/_dev/AntiGravity/InformaticaBaas/grondslagen/automaten/quizes/quiz-automaten.txt).
2. Voeg een nieuwe vraag toe of pas een bestaande vraag/antwoord aan.
3. Voer in de terminal uit: `python3 tools/moodle_converter.py --quizzes`.
4. Het bestand `moodle-vragen-automaten.xml` wordt onmiddellijk bijgewerkt en is direct klaar voor import in Moodle!
