# Design System Style Guide: Embeds

This style guide documents the styling rules and visual standards for all embedded HTML interactive components. Following these rules ensures that all embeds integrate seamlessly with the parent page layout (e.g., Moodle) and provide consistent readability and legibility.

## 1. Typography & Contrast

### Main Paragraphs
- **Class**: `text-sm md:text-base text-slate-700 leading-relaxed`
- **Use**: For general intro paragraphs or major descriptive blocks. Avoid using `text-xs text-slate-500` which is too small and lacks sufficient contrast.

### Card Headings
- **Class**: `text-sm md:text-base font-bold text-slate-800` or `text-xs md:text-sm font-bold text-slate-800`
- **Use**: For intermediate subheadings inside cards or visual sections.

### Card Paragraphs & Subtexts
- **Class**: `text-xs md:text-sm text-slate-600 leading-relaxed` or `text-xs text-slate-600 leading-relaxed`
- **Use**: For secondary explanations, details, or card descriptions.

### Labels & Identifiers
- **Class**: `text-[10px] font-bold text-teal-600 uppercase tracking-widest` (for "Interactieve Tool", "Vraag 1", etc.) or `text-[10px] font-bold text-slate-400 uppercase tracking-wider`.

---

## 2. Headings, Text Formatting & No LaTeX

- **Clean Headings**: Emojis (such as `💻`, `🧠`, `🕹️`, `🎭`, `🔓`, etc.) should be removed from all primary page headers (`<h2>`). Emojis often clash with host site styles or screen readers.
- **Section Headers**: Remove emojis (such as `✏️` or `📝`) from the `<h3>` section headers like "Zelf-test" or "Vragen & Oefeningen".
- **No Raw LaTeX**: Never use raw LaTeX delimiters (`$...$` of `$$...$$`) in HTML embed files. Without an active MathJax/KaTeX script, these render as ugly literal code (e.g. `$1 \to 4$`). Always use standard HTML entities and tags instead:
  - Pijlen: `&rarr;` (&rarr;), `&larr;` (&larr;), `&harr;` (&harr;)
  - Symbolen: `&infin;` (&infin;), `&delta;` (&delta;), `&empty;` (&empty;)
  - Indexen en code: `S<sub>0</sub>`, `<code>A</code>`, `<code>B</code>`, `<em>n</em>`

---

## 3. Simulator / FSM Components

- **Visual Diagrams**: Maintain high visibility and legibility of FSM nodes and transitions. SVG elements representing FSMs should scale up to have comfortable breathing room (aim for a height of at least `200px` to `270px` for main diagrams).
- **Responsive Layout**: For multi-column visual components, set column wrappers to a comfortable layout height (e.g., `h-[360px]` instead of `h-[300px]`) and use flexbox with proper padding to prevent layout crowding.

---

## 4. Self-test & Interactive Quizzes

- **Question Text**: Use `text-xs md:text-sm font-semibold text-slate-700` for question descriptions.
- **Buttons Options**: Use `text-xs` instead of `text-[10px]`.
- **Dynamic JavaScript Classes**: Dynamic response highlights (success/error states) in checking scripts must apply `text-xs` classes to preserve the updated styling at runtime.
- **Dynamic Resizing**: Avoid setting fixed heights (like `h-[106px]`) on quiz boxes or panels that display dynamic text feedback. Use minimum heights (such as `min-h-[116px]`) so the containers grow naturally when feedback is revealed, preventing content clipping.

---

## 5. ODS Spreadsheet File Standards (Moodle Quiz Files)

When creating or modifying OpenDocument Spreadsheet (`.ods`) files for Moodle quizzes in `embeds/quizes/`:

1. **Template Base**: Always use a verified base template (e.g. `Moodle Vragen.ods`) to preserve OpenDocument styles, meta files, and sheet formula structures.
2. **Cell Attributes**: Every cell `<table:table-cell>` in `content.xml` MUST specify explicit value types: `office:value-type="string"` (or `"float"`) and `calcext:value-type="..."`. Missing `office:value-type` causes LibreOffice, Excel, and Numbers to render an empty worksheet.
3. **ZIP Header & Mimetype**: The `mimetype` file MUST be the very first file inside the ZIP archive and MUST be stored **uncompressed (`ZIP_STORED`)** with exact string `application/vnd.oasis.opendocument.spreadsheet`.
4. **Moodle Emoticon Escaping**: In Moodle XML and quiz text strings, never write plain text `(n)` which triggers Moodle's emoticon filter (turning `(n)` into 👎). Always escape $n$ using HTML tags: `O(<span>n</span>)` or `O(<i>n</i>)`.

---

## 6. Iframe Embed Auto-Resizing & Height Management (Anti-Ratchet Protocol)

Interactive embeds are frequently displayed in parent page iframes (e.g. inside Moodle quizzes, lesson pages, or host portals). To ensure that embeds fit snugly without leaving huge empty blank spaces or trapped heights when responsive layouts change or tabs switch, strictly adhere to the following protocol:

### 1. Never use `min-h-screen` on `<body>`
- ❌ **Avoid**: `<body class="bg-slate-50 min-h-screen p-4">`
- ✅ **Use**: `<body class="bg-slate-50 p-4">` (or `min-h-0`)
- **Reason**: In Tailwind, `min-h-screen` applies `min-height: 100vh`. Inside an `<iframe>`, `100vh` equals the current iframe viewport height. When an embed starts in a narrow view (e.g. columns stacked vertically at 1200px) and the user widens the screen so elements stand side-by-side (needing only ~650px), `100vh` keeps the body element at 1200px, leaving a massive empty gap below the embed.

### 2. Never measure `document.documentElement.scrollHeight`
- ❌ **Avoid**: `iframe.style.height = document.documentElement.scrollHeight + 'px'`
- **Reason**: Under the W3C CSSOM specification, `document.documentElement.scrollHeight` is `Math.max(clientHeight, contentHeight)`. Because `clientHeight` is the iframe's current height, this creates a "height ratchet": the iframe can grow, but can never shrink back down.

### 3. Standard Auto-Resize Implementation
Always measure the true bounding rectangle of the root application card (`#app` or `#app-card`) plus the computed vertical padding/margins of the body:

```javascript
// Auto-resizing logic that accurately measures true content height (allows shrinking down cleanly)
function getAppHeight() {
    const card = document.getElementById('app') || 
                 document.getElementById('app-card') || 
                 document.querySelector('.max-w-5xl') || 
                 document.querySelector('.max-w-4xl') || 
                 document.body.firstElementChild;
    if (card) {
        const cardRect = card.getBoundingClientRect();
        const bodyStyle = window.getComputedStyle(document.body);
        const padTop = parseFloat(bodyStyle.paddingTop) || 0;
        const padBottom = parseFloat(bodyStyle.paddingBottom) || 0;
        const marginTop = parseFloat(bodyStyle.marginTop) || 0;
        const marginBottom = parseFloat(bodyStyle.marginBottom) || 0;
        // 4px buffer prevents sub-pixel scrollbars
        return Math.ceil(cardRect.height + padTop + padBottom + marginTop + marginBottom + 4);
    }
    return Math.ceil(document.body.getBoundingClientRect().height);
}

let resizeTimeout;
function sendHeight() {
    if (window.parent && window.parent !== window) {
        const height = getAppHeight();
        if (!height || height < 50) return;

        // Same-origin direct resize
        try {
            const iframe = window.frameElement;
            if (iframe) {
                iframe.style.height = height + 'px';
            }
        } catch (e) {}

        // Cross-origin message for index.html / custom parent listener
        window.parent.postMessage({
            type: 'resize-iframe',
            height: height,
            iframeSrc: window.location.pathname
        }, '*');

        // Cross-origin message for Moodle / standard players
        window.parent.postMessage({
            type: 'resize',
            height: height
        }, '*');
    }
}

function debouncedSendHeight() {
    sendHeight();
    clearTimeout(resizeTimeout);
    resizeTimeout = setTimeout(sendHeight, 60);
}

window.addEventListener('load', debouncedSendHeight);
window.addEventListener('resize', debouncedSendHeight);

if (typeof ResizeObserver !== 'undefined') {
    const resizeObserver = new ResizeObserver(debouncedSendHeight);
    const card = document.getElementById('app') || document.getElementById('app-card') || document.body.firstElementChild;
    if (card) resizeObserver.observe(card);
    resizeObserver.observe(document.body);
} else if (typeof MutationObserver !== 'undefined') {
    const observer = new MutationObserver(debouncedSendHeight);
    observer.observe(document.body, { attributes: true, childList: true, subtree: true });
}
```


