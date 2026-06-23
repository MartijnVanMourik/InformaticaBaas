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

## 2. Headings & Emoji Usage

- **Clean Headings**: Emojis (such as `💻`, `🧠`, `🕹️`, `🎭`, `🔓`, etc.) should be removed from all primary page headers (`<h2>`). Emojis often clash with host site styles or screen readers.
- **Section Headers**: Remove emojis (such as `✏️` or `📝`) from the `<h3>` section headers like "Zelf-test" or "Vragen & Oefeningen".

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
