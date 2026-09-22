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

---

## 5. Inleveropdrachten & JPG Export Standaard (html2canvas)

Voor interactieve werkvormen en praktische opdrachten (zoals de kasteel-escape room bij automaten) kunnen leerlingen hun gemaakte werk via één druk op de knop exporteren als een `.jpg`-afbeelding en inleveren in Moodle.

### A. Kernprincipes voor Inlever-exports in Moodle
1. **Geen Naam- of Klasvelden:** De interactieve HTML-pagina draait ingebed binnen Moodle. De leerling is daar al ingelogd en levert de JPG in onder zijn/haar eigen gebruikersprofiel. Vraag daarom **geen** naam of klas op in de UI.
2. **Downloadlocatie:** De browser downloadt het bestand direct naar de standaard **Downloads-map** van de leerling.
3. **Standaard Inlevertekst:** Toon na de download altijd de vaste melding:  
   *`🎉 Goed gedaan! Het bestand [naam].jpg staat nu in je Downloads-map. Lever dit bestand in onderaan de pagina.`*
4. **Standalone Import:** Laad de bibliotheek `html2canvas` via CDN in de `<head>`:
   ```html
   <script src="https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js"></script>
   ```

---

### B. HTML Structuur & `data-html2canvas-ignore`

Bij het maken van een snapshot moeten alleen de opdrachten, studentantwoorden en feedback zichtbaar zijn, **niet** de knoppen of tijdelijke laadstatus:

```html
<!-- 1. Melding bij downloaden: ALTIJD BUITEN het opdrachtenblok plaatsen met ignore-vlag -->
<div id="export-feedback-msg" data-html2canvas-ignore="true" class="hidden p-3 rounded-xl text-xs font-medium border shadow-sm"></div>

<!-- 2. Het te exporteren opdrachtenblok -->
<div id="opdrachten-blok" class="p-4 md:p-6 bg-slate-50 border border-slate-200 rounded-xl space-y-5">

    <!-- Interactieve werkbalk op scherm (wordt verborgen op de JPG) -->
    <div id="interactive-header-row" class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-slate-200/80 pb-4">
        <div>
            <span class="text-[10px] font-bold text-teal-600 uppercase tracking-widest block">Zelf aan de slag</span>
            <h3 class="text-xs md:text-sm font-bold text-slate-800 uppercase tracking-wider">Titel van de Opdracht</h3>
        </div>
        <!-- Exportknop krijgt data-html2canvas-ignore="true" -->
        <button type="button" id="btn-export-jpg" onclick="exportOpdrachtenAsJpg()" data-html2canvas-ignore="true" 
            class="px-4 py-2.5 bg-gradient-to-r from-teal-600 to-emerald-600 hover:from-teal-700 hover:to-emerald-700 text-white font-bold text-xs rounded-xl transition active:scale-95 shadow-sm flex items-center gap-2 cursor-pointer shrink-0">
            <span>📸 Exporteer als JPG voor inlevering</span>
        </button>
    </div>

    <!-- Professionele Inleverkoptekst (standaard verborgen op scherm, zichtbaar gemaakt op de JPG) -->
    <div id="export-student-stamp" class="hidden p-4 bg-slate-900 text-white rounded-xl flex items-center justify-between border border-slate-800 shadow-sm">
        <div>
            <span class="text-[10px] uppercase font-bold tracking-widest text-teal-400 block">Informatica &bull; Module &bull; Onderwerp</span>
            <h3 class="text-base font-extrabold text-white tracking-wide">Titel van de Uitwerking</h3>
        </div>
        <div class="text-right text-xs text-slate-300 font-medium">
            <span class="inline-block px-2.5 py-1 bg-slate-800 border border-slate-700 rounded-lg text-teal-300 font-mono text-[11px]" id="stamp-date"></span>
        </div>
    </div>

    <!-- Inhoud van de vragen ... -->

    <!-- Hints/Tips container: ALTIJD negeren op de snapshot -->
    <div class="pt-1" data-html2canvas-ignore="true">
        <button onclick="toggleHints()" id="btn-hints">💡 Klik voor tips</button>
        <div id="hints-box" class="hidden">...</div>
    </div>
</div>
```

---

### C. De `html2canvas` `<input>` Render-Bug & de `onclone` Oplossing

> [!CAUTION]
> **Belangrijke HTML2Canvas Valkuil bij `<input>` Velden:**  
> `html2canvas` heeft een bekende bug bij het renderen van native `<input type="text">` elementen. Door afwijkende CSS-line-height en baseline-berekeningen drukt de canvas-engine de getypte tekst vaak helemaal plat tegen de onderste rand van het vakje (waardoor alleen puntjes of liggende streepjes zichtbaar blijven).

**De Oplossing (altijd toepassen):**  
Gebruik de `onclone: (clonedDoc) => { ... }` callback van `html2canvas`. In de gekloonde DOM vervang je elk `<input>` veld programmatisch door een styled `<div>` badge. Hierdoor rendert de tekst 100% scherp, verticaal gecentreerd en zonder clipping.

---

### D. Herbruikbaar JavaScript Export Template

Kopieer dit patroon bij het toevoegen van een exporteer-knop aan een nieuwe opdracht:

```javascript
async function exportOpdrachtenAsJpg() {
    const btn = document.getElementById('btn-export-jpg');
    const feedbackMsg = document.getElementById('export-feedback-msg');
    const stamp = document.getElementById('export-student-stamp');
    const stampDate = document.getElementById('stamp-date');

    // 1. Voer automatische controles uit op ingevulde velden als leerling nog niet op controleer had gedrukt
    if (typeof validateStudentRoutes === 'function') validateStudentRoutes();

    // 2. Sync alle inputwaarden expliciet naar DOM-attributen
    const allInputs = document.querySelectorAll('#opdrachten-blok input');
    allInputs.forEach(inp => inp.setAttribute('value', inp.value));

    // 3. Vul datum en tijd in op de inleverkoptekst
    if (stampDate) {
        const now = new Date();
        stampDate.textContent = `Opgeslagen op: ${now.toLocaleDateString('nl-NL')} ${now.toLocaleTimeString('nl-NL', { hour: '2-digit', minute: '2-digit' })}`;
    }

    const originalBtnHtml = btn.innerHTML;
    btn.disabled = true;
    btn.innerHTML = '<span>⏳ JPG genereren...</span>';
    if (feedbackMsg) {
        feedbackMsg.className = 'p-3 bg-amber-50 border border-amber-300 text-amber-800 rounded-xl text-xs font-medium block shadow-sm';
        feedbackMsg.textContent = 'Moment geduld... De opdrachten worden omgezet naar een JPG-afbeelding.';
    }
    if (typeof sendHeight === 'function') sendHeight();

    try {
        // Korte pauze zodat eventuele layout updates zijn doorgevoerd
        await new Promise(r => setTimeout(r, 120));

        const target = document.getElementById('opdrachten-blok');
        const canvas = await html2canvas(target, {
            scale: 2, // 2x resolutie voor haarscherpe letters en cijfers (Retina-kwaliteit)
            backgroundColor: '#ffffff',
            useCORS: true,
            logging: false,
            onclone: (clonedDoc) => {
                // A. Toon de inlever-header in de gekloonde snapshot
                const clonedStamp = clonedDoc.getElementById('export-student-stamp');
                if (clonedStamp) clonedStamp.classList.remove('hidden');

                // B. Verberg de interactieve actiebalk
                const clonedHeader = clonedDoc.getElementById('interactive-header-row');
                if (clonedHeader) clonedHeader.style.display = 'none';

                // C. Verberg interactieve controleerknoppen zodat feedback rustig en ruim getoond wordt
                const checkButtons = clonedDoc.querySelectorAll('#opdrachten-blok button:not(.preserve-export)');
                checkButtons.forEach(b => b.style.display = 'none');

                // D. CRUCIALE FIX: Vervang alle <input> velden door styled <div> elementen
                const inputs = clonedDoc.querySelectorAll('#opdrachten-blok input');
                inputs.forEach(input => {
                    const orig = document.getElementById(input.id);
                    const val = (orig ? orig.value : input.value || '').trim().toUpperCase();

                    const badge = clonedDoc.createElement('div');
                    badge.style.display = 'inline-flex';
                    badge.style.alignItems = 'center';
                    badge.style.justifyContent = 'center';
                    badge.style.boxSizing = 'border-box';
                    badge.style.height = '34px';
                    badge.style.padding = '4px 10px';
                    badge.style.fontFamily = 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace';
                    badge.style.fontSize = '13px';
                    badge.style.fontWeight = '700';
                    badge.style.letterSpacing = '0.12em';
                    badge.style.borderRadius = '6px';
                    badge.style.width = input.classList.contains('w-28') ? '120px' : '100%';

                    if (val) {
                        badge.style.backgroundColor = '#ecfdf5'; // zacht groen/teal
                        badge.style.border = '2px solid #059669'; // duidelijke emerald rand
                        badge.style.color = '#065f46'; // donker contrastrijk groen
                        badge.textContent = val;
                    } else {
                        badge.style.backgroundColor = '#f8fafc';
                        badge.style.border = '1.5px dashed #cbd5e1';
                        badge.style.color = '#94a3b8';
                        badge.textContent = '—';
                    }

                    input.parentNode.replaceChild(badge, input);
                });
            }
        });

        // Converteer canvas naar JPEG Data URL (hoge kwaliteit 0.95)
        const imgData = canvas.toDataURL('image/jpeg', 0.95);
        const filename = 'inleveropdracht.jpg';

        // Trigger automatische browserdownload
        const link = document.createElement('a');
        link.download = filename;
        link.href = imgData;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);

        // Succesfeedback volgens de Moodle-standaard
        btn.innerHTML = '<span>✅ Gedownload!</span>';
        if (feedbackMsg) {
            feedbackMsg.className = 'p-3 bg-emerald-50 border border-emerald-300 text-emerald-900 rounded-xl text-xs font-medium block shadow-sm';
            feedbackMsg.innerHTML = `🎉 <strong>Goed gedaan!</strong> Het bestand <code class="bg-emerald-100 text-emerald-950 px-1.5 py-0.5 rounded font-mono font-bold">${filename}</code> staat nu in je <strong>Downloads-map</strong>. Lever dit bestand in onderaan de pagina.`;
        }

        setTimeout(() => {
            btn.innerHTML = originalBtnHtml;
            btn.disabled = false;
        }, 4000);
    } catch (err) {
        console.error('Export fout:', err);
        btn.innerHTML = originalBtnHtml;
        btn.disabled = false;
        if (feedbackMsg) {
            feedbackMsg.className = 'p-3 bg-rose-50 border border-rose-300 text-rose-800 rounded-xl text-xs font-semibold block shadow-sm';
            feedbackMsg.textContent = 'Er ging iets mis bij het genereren van de JPG: ' + err.message;
        }
    } finally {
        if (typeof sendHeight === 'function') sendHeight();
    }
}
```

