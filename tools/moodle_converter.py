#!/usr/bin/env python3
"""
Moodle & Bronmateriaal Converter
================================
Automatiseert de generatie van exportformaten (Moodle XML, Woordenlijst XML, HTML embeds)
vanuit menselijk leesbare plaintext bronbestanden (.txt, .csv).

Gebruik:
    python3 tools/moodle_converter.py --all
    python3 tools/moodle_converter.py --quizzes
    python3 tools/moodle_converter.py --glossaries
    python3 tools/moodle_converter.py --leerdoelen
"""

import os
import re
import html
import csv
import argparse
import xml.etree.ElementTree as ET

def escape_moodle_text(text):
    """
    Escapes HTML and prevents Moodle's emoticon filter from turning (n) into 👎.
    """
    if not text:
        return ""
    # Escapes O(n) to O(<i>n</i>) or (n) to (<i>n</i>)
    text = re.sub(r'\(n\)', r'(<i>n</i>)', text)
    text = re.sub(r'\(N\)', r'(<i>N</i>)', text)
    text = re.sub(r'O\(n\^2\)', r'O(<i>n</i>²)', text)
    text = re.sub(r'O\(2\^n\)', r'O(2<sup><i>n</i></sup>)', text)
    return text.strip()

# ---------------------------------------------------------------------------
# 1. QUIZ: Plaintext TXT -> Moodle XML
# ---------------------------------------------------------------------------
def txt_to_moodle_xml(txt_path, category_name=None):
    """
    Converteert een menselijk leesbaar quiz.txt bestand naar Moodle XML formaat.
    
    Verwachte syntax in txt_path:
        Vraag [nr]: [Vraagtekst]
        A. [Optie A]
        B. [Optie B]
        C. [Optie C]
        D. [Optie D]
        
        Correct antwoord: [A/B/C/D]
        Uitleg: [Feedback] (optioneel)
        Tags: [Tag1, Tag2] (optioneel)
        ---
    """
    with open(txt_path, 'r', encoding='utf-8') as f:
        content = f.read()

    category = category_name or os.path.splitext(os.path.basename(txt_path))[0].replace('quiz-', '').replace('-', ' ').title()

    quiz_el = ET.Element('quiz')
    
    # Category question
    cat_q = ET.SubElement(quiz_el, 'question', type='category')
    cat_node = ET.SubElement(cat_q, 'category')
    ET.SubElement(cat_node, 'text').text = f"$/top/{category}"

    # Split on question markers reliably
    blocks = re.split(r'(?=\n\s*Vraag\s*\d+:)', '\n' + content)
    q_count = 0

    for block in blocks:
        block = block.strip()
        if not block or block.startswith('DEEL') or block.startswith('QUIZ:'):
            continue
        
        # Match question header
        q_match = re.search(r'Vraag\s*(\d+)?:?\s*(.*?)(?=\n[A-Fa-f]\.|\Z)', block, re.DOTALL)
        if not q_match:
            continue
            
        q_num = q_match.group(1) or str(q_count + 1)
        q_text = escape_moodle_text(q_match.group(2).strip())
        
        # Answers (must start at the beginning of a line)
        answers = re.findall(r'(?:^|\n)\s*([A-Fa-f])\.\s*(.*?)(?=\n\s*[A-Fa-f]\.|\n\s*Correct antwoord:|\n\s*Uitleg:|\n\s*Tags:|\Z)', block, re.DOTALL)
        if not answers:
            continue
            
        # Correct answer
        corr_match = re.search(r'Correct antwoord:\s*([A-Fa-f])', block)
        correct_letter = corr_match.group(1).upper() if corr_match else 'A'
        
        # Explanation / Feedback
        fb_match = re.search(r'Uitleg:\s*(.*?)(?=\nTags:|\Z)', block, re.DOTALL)
        feedback = escape_moodle_text(fb_match.group(1).strip()) if fb_match else ""
        
        # Tags
        tags_match = re.search(r'Tags:\s*(.*?)(?=\Z)', block)
        tags = [t.strip() for t in tags_match.group(1).split(',')] if tags_match else [category]

        # Build XML question
        q_el = ET.SubElement(quiz_el, 'question', type='multichoice')
        
        name_el = ET.SubElement(q_el, 'name')
        name_text = re.sub(r'<[^>]+>', '', q_text)[:65] + '...'
        ET.SubElement(name_el, 'text').text = f"{category} - {name_text}"
        
        qt_el = ET.SubElement(q_el, 'questiontext', format='html')
        ET.SubElement(qt_el, 'text').text = f"<p>{q_text}</p>"
        
        fb_el = ET.SubElement(q_el, 'generalfeedback', format='html')
        ET.SubElement(fb_el, 'text').text = f"<p>{feedback}</p>" if feedback else ""
        
        ET.SubElement(q_el, 'defaultgrade').text = "1.0000000"
        ET.SubElement(q_el, 'penalty').text = "0.3333333"
        ET.SubElement(q_el, 'hidden').text = "0"
        ET.SubElement(q_el, 'single').text = "true"
        ET.SubElement(q_el, 'shuffleanswers').text = "true"
        ET.SubElement(q_el, 'answernumbering').text = "abc"
        
        for letter, a_text in answers:
            a_text_escaped = escape_moodle_text(a_text.strip())
            fraction = "100" if letter.upper() == correct_letter else "0"
            ans_el = ET.SubElement(q_el, 'answer', fraction=fraction, format='html')
            ET.SubElement(ans_el, 'text').text = f"<p>{a_text_escaped}</p>"
            
        tags_el = ET.SubElement(q_el, 'tags')
        for t in tags:
            tag_sub = ET.SubElement(tags_el, 'tag')
            ET.SubElement(tag_sub, 'text').text = t
            
        q_count += 1

    xml_str = ET.tostring(quiz_el, encoding='utf-8', xml_declaration=True).decode('utf-8')
    # Prettify indentation lightly
    xml_str = xml_str.replace('><', '>\n  <')
    return xml_str, q_count

# ---------------------------------------------------------------------------
# 2. BEGRIPPEN: Plaintext Markdown Tabel -> Moodle Glossary XML
# ---------------------------------------------------------------------------
def txt_to_moodle_glossary(txt_path):
    """
    Converteert begrippen-*.txt (Markdown tabel) naar Moodle Woordenlijst XML.
    """
    with open(txt_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    entries = []
    for line in lines:
        if line.strip().startswith('|') and not line.strip().startswith('| :') and not 'Begrip' in line:
            parts = [p.strip() for p in line.strip().split('|')[1:-1]]
            if len(parts) >= 4:
                term = re.sub(r'\*\*(.*?)\*\*', r'\1', parts[0])
                cat = parts[1]
                defin = escape_moodle_text(parts[3])
                entries.append((term, cat, defin))
                
    root = ET.Element('GLOSSARY')
    info = ET.SubElement(root, 'INFO')
    ET.SubElement(info, 'NAME').text = os.path.basename(txt_path).replace('.txt', '')
    ET.SubElement(info, 'INTRO').text = "Geconsolideerde begrippenlijst voor informatica."
    ET.SubElement(info, 'ALLOWDUPLICATEDENTRIES').text = "0"
    ET.SubElement(info, 'DISPLAYFORMAT').text = "dictionary"
    ET.SubElement(info, 'SHOWALPHABET').text = "1"
    ET.SubElement(info, 'SHOWALL').text = "1"
    
    entries_node = ET.SubElement(root, 'ENTRIES')
    for term, cat, defin in entries:
        entry_node = ET.SubElement(entries_node, 'ENTRY')
        ET.SubElement(entry_node, 'CONCEPT').text = term
        ET.SubElement(entry_node, 'DEFINITION').text = f"<p>{defin}</p>"
        ET.SubElement(entry_node, 'FORMAT').text = "1"
        ET.SubElement(entry_node, 'USEDYNALINK').text = "1"
        ET.SubElement(entry_node, 'CASESENSITIVE').text = "0"
        ET.SubElement(entry_node, 'FULLMATCH').text = "1"
        ET.SubElement(entry_node, 'TEACHERENTRY').text = "1"
        
    xml_str = ET.tostring(root, encoding='utf-8', xml_declaration=True).decode('utf-8')
    return xml_str, len(entries)

# ---------------------------------------------------------------------------
# 3. LEERDOELEN: Plaintext CSV/TXT -> HTML Embed
# ---------------------------------------------------------------------------
def sync_leerdoelen_html(csv_path, html_path, title):
    """
    Genereert een standalone Moodle HTML embed vanuit een CSV bestand.
    """
    items = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            items.append(row.get('description', ''))
            
    html_out = [
        '<div class="c4lv-learningoutcomes c4l-ordered-list-variant c4l-full-width-variant" aria-label="Leerdoelen">',
        f'  <h6 class="c4l-learningoutcomes-title">{title}</h6>',
        '  <ul class="c4l-learningoutcomes-list">'
    ]
    for it in items:
        html_out.append(f'    <li>{html.escape(it)}</li>')
    html_out.extend(['  </ul>', '</div>\n'])
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(html_out))
    return len(items)

def main():
    parser = argparse.ArgumentParser(description="Synchroniseer plaintext bronmateriaal naar Moodle exportformaten.")
    parser.add_argument('--all', action='store_true', help="Synchroniseer alle onderdelen.")
    parser.add_argument('--quizzes', action='store_true', help="Genereer Moodle XML's vanuit .txt quizzen.")
    parser.add_argument('--glossaries', action='store_true', help="Genereer Moodle Woordenlijst XML vanuit begrippen .txt.")
    args = parser.parse_args()

    do_quizzes = args.quizzes or args.all or not args.glossaries
    do_glossaries = args.glossaries

    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print(f"=== Moodle Converter gestart in: {root_dir} ===\n")

    # Quizzes
    if do_quizzes:
        for root, dirs, files in os.walk(root_dir):
            if 'quizes' in root:
                for file in files:
                    if file.endswith('.txt') and (file.startswith('quiz') or 'quiz' in file):
                        txt_path = os.path.join(root, file)
                        base_name = file.replace('.txt', '')
                        xml_name = f"moodle-vragen-{base_name.replace('quiz-', '')}.xml"
                        xml_path = os.path.join(root, xml_name)
                        try:
                            xml_str, q_count = txt_to_moodle_xml(txt_path)
                            if q_count > 0:
                                with open(xml_path, 'w', encoding='utf-8') as f:
                                    f.write(xml_str)
                                print(f"✅ Quiz XML gegenereerd ({q_count} vragen): {xml_path}")
                        except Exception as e:
                            print(f"⚠️ Fout bij {txt_path}: {e}")

    # Glossaries (optioneel via --glossaries)
    if do_glossaries:
        for root, dirs, files in os.walk(root_dir):
            if 'begrippen' in root:
                for file in files:
                    if file.startswith('begrippen') and file.endswith('.txt'):
                        txt_path = os.path.join(root, file)
                        # target XML inside quizes folder of the same domain
                        domain_dir = os.path.dirname(root)
                        quiz_dir = os.path.join(domain_dir, 'quizes')
                        if os.path.exists(quiz_dir):
                            xml_name = f"moodle-woordenlijst-{os.path.basename(domain_dir)}.xml"
                            xml_path = os.path.join(quiz_dir, xml_name)
                            try:
                                xml_str, count = txt_to_moodle_glossary(txt_path)
                                with open(xml_path, 'w', encoding='utf-8') as f:
                                    f.write(xml_str)
                                print(f"✅ Woordenlijst XML gegenereerd ({count} termen): {xml_path}")
                            except Exception as e:
                                print(f"⚠️ Fout bij woordenlijst {txt_path}: {e}")

    print("\nSynchronisatie voltooid!")

if __name__ == '__main__':
    main()
