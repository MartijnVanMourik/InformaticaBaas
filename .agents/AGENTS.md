# Workspace Customizations & Behavioral Rules

## ODS Spreadsheet Generation Protocol (Moodle Quizzes)

Whenever generating or modifying OpenDocument Spreadsheet (`.ods`) files in `embeds/quizes/`:

1. **ODF Base Template**: Always use a verified ODS base template (such as `Moodle Vragen.ods`) rather than writing minimal XML from scratch.
2. **Cell Attributes**: In `content.xml`, every `<table:table-cell>` element MUST have explicit value-type attributes: `office:value-type="string"` (or `"float"`) and `calcext:value-type="..."`. Omitting `office:value-type` causes spreadsheet viewers (LibreOffice, Excel, Numbers) to display a blank worksheet.
3. **Mimetype Zip Storage**: The file `mimetype` MUST be the first file in the ZIP archive and MUST be stored **uncompressed (`ZIP_STORED`)** with content `application/vnd.oasis.opendocument.spreadsheet`.
4. **Moodle Emoticon Filter Escaping**: Never write plain text `(n)` in HTML or Moodle XML strings as Moodle's emoticon filter parses `(n)` into a thumbs-down emoji 👎. Always wrap $n$ in HTML tags: `O(<span>n</span>)` or `O(<i>n</i>)`.
