# Workspace Customizations & Behavioral Rules

## Repository Architecture & Mappenstructuur

Bij het toevoegen, bewerken of verplaatsen van inhoud **altijd** de architectuurrichtlijnen volgen uit `ARCHITECTUUR.md`:
1. **Hoofddomeinen:** Nieuwe onderwerpen horen thuis in hun eigen domeinmap (kebab-case, bijv. `grondslagen/`, `maatschappij-en-informatica/`, `digitalisering/`).
2. **Vaste Subdirectories:** Elk onderwerp/subdomein bevat altijd de 3 vaste mappen: `quizes/`, `leerdoelen/` en `begrippen/`.
3. **Standalone Embeds:** Alle `.html` embeds moeten 100% zelfstandig blijven (geen imports die Moodle-inbedding breken) en voldoen aan `STYLE_GUIDE.md`.
4. **Centraal Dashboard:** Nieuwe domeinen registreren in de centrale hub `index.html` in de root.

## Bronmateriaal & Quizzen Protocol (Plaintext Single Source of Truth)

Alle educatieve bronmaterialen worden bijgehouden volgens de richtlijnen in `STANDAARDEN.md`:
1. **Plaintext Single Source of Truth:** Quizzen (`quiz-*.txt`), begrippen (`begrippen-*.txt`) en leerdoelen (`leerdoelen-*.csv`, `*-checklist.txt`) worden primair bewerkt als platte tekst. Er worden **geen** binaire `.ods`-spreadsheets meer gebruikt.
2. **Standaard 5 Antwoordopties:** Elke meerkeuzevraag in een quiz heeft **altijd exact 5 antwoordopties (A t/m E)** (1 correct antwoord en 4 afleiders).
3. **Geautomatiseerde Moodle Export:** Na het bewerken van `.txt` quizzen worden geldige Moodle XML-bestanden gegenereerd via `python3 tools/moodle_converter.py --quizzes`.
4. **Moodle Emoticon Filter Escaping:** Schrijf in HTML- of Moodle XML-strings **nooit** platte tekst `(n)`. Moodle's emoticon-filter parseert `(n)` automatisch naar een thumbs-down emoji 👎. Wrap $n$ altijd in HTML-tags: `O(<span>n</span>)` of `O(<i>n</i>)`.
