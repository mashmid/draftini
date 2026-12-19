# Draftini — product and design notes

Draftini is a document editor for people who make documents with structure: reports, briefs and notes with photos. You write on a page and drag ready-made blocks ("widgets") onto it, such as a photo square. The page handles size and alignment for you.

This repository is a visual proof of concept. Streamlit serves one page, `editor.html`, in a full-window iframe. There is no backend yet: documents live in memory and reset when you reload.

Run it with `uv run app.py` and open http://localhost:8501.

## Layout

```
┌────────────┬──────────────────────────────────────┬────────────┐
│ Account    │ Title              Saved ◐ Export Share│ Widgets    │
│ New doc    ├──────────────────────────────────────┤            │
│ Search     │ ↶ ↷ | Style | B I U | align | ¶ comment│ tiles      │
│ Files      │                                      │ Heading    │
│  Projects  │            ┌──────────┐              │ Checklist  │
│  Personal  │            │   page   │              │ Callout    │
│            │            └──────────┘              │ Quote      │
│            │                                      │ Divider    │
└────────────┴──────────────────────────────────────┴────────────┘
   264 px                 flexible                     288 px
```

- **Left panel: where things are.** The account switcher, the New document button (which opens the template picker), file search and the folder tree.
- **Middle: the work.** The top bar holds the title, save status, the page appearance switch, Export and Share. The toolbar holds formatting, with the comment button (an icon) on the far right.
- **Right panel: what you can add.** Widgets as a two-column grid of tiles, each an icon and a name.

Templates appear only after you click New document. They are a choice you make when you start, not something to keep on screen.

## Design style

**Quiet tool, loud content.** The app frame stays dark and recedes. The page is the brightest, most detailed thing on screen. Color is used for one thing: showing where an action will land or what is selected.

### Principles

1. **One accent, one meaning.** Blue means "here is where it goes" or "this is selected". It is never decoration.
2. **Show the result before it happens.** Dragging shows the drop line or the empty "Place here" square in its real size and position.
3. **Feedback on every touch.** Hover lifts a widget. Pressing pushes it in. Dragging picks it up as a tilted card. Dropping flashes the new block once. Cancelling sends the card back to where it came from.
4. **Few surfaces.** Four greys build the whole frame. New surfaces need a reason.
5. **No ornament.** No gradients, glow, badges, decorative rules, uppercase labels, or tilted or bouncing cards. Hierarchy comes from size, weight and spacing.
6. **No instructions on screen.** Controls explain themselves through their shape and their feedback, not through hint sentences, descriptions under items, or labels over small groups. Shortcuts and details live in tooltips. If a control needs a sentence to be understood, fix the control.

### Color tokens

| Token | Hex | Use |
| --- | --- | --- |
| `--canvas` | `#0d0e10` | Behind the page |
| `--panel` | `#131417` | Side panels, top bar, toolbar |
| `--hover` | `#1b1c20` | Hover fill |
| `--active` | `#22242a` | Selected or pressed fill |
| `--line` | `#24262b` | Dividers and borders |
| `--text` | `#e7e8ea` | Primary text (about 16:1 on panel) |
| `--muted` | `#9b9ea6` | Secondary text (about 7:1 on panel) |
| `--faint` | `#6f727a` | Icons and placeholders only, never body text |
| `--accent` | `#5a8dee` | Drop targets, focus rings, selection |
| `--accent-strong` | `#3d6fd9` | Primary buttons with white text (about 4.6:1) |

**Page appearance.** The page has its own dark and light sets (`--p-*` variables on `.page`). The top-bar switch changes only the page. The app frame always stays dark. On a light page, body text is `#2b2d31` and secondary text is `#5f6368` on white, at about 6:1.

### Type

- **Typeface:** the app frame uses Inter, falling back to the system UI font. Document text uses David, the classic Hebrew and Latin serif. Where David isn't installed (it ships with Windows), the page loads David Libre from Google Fonts. Body text is 18 px on 28 px lines, because David runs small.
- **App frame:** 13–14 px; 12 px for secondary text; 500–600 weight for names and headings.
- **Page:** 15.5 px body at a 1.7 line height. Title 30 px at 650 weight. Section headings 19 px at 600 weight.
- **Case:** sentence case for every label ("New document", not "New Document").

### Shape, space and motion

- **Corner radius:** 8 px for controls and cards, 10–14 px for floating layers (menus, the dialog, the drag card), 4 px for the page.
- **Spacing:** a 4 px grid. Panels use 12–20 px insets.
- **Motion:** 150–250 ms with one ease-out curve (`cubic-bezier(.2,.8,.2,1)`). Only the object you touched moves. With reduced motion turned on, every animation is skipped and the result appears immediately.

## Icons

- **Grid:** draw on a 24 × 24 grid and display at 16 px (24 px inside empty states).
- **Stroke:** 1.6 px with round caps and round joins. No fills, except dots of 1–1.5 px radius.
- **Color:** one color only, always `currentColor`, so icons follow text color and state. Never two-tone, never gradients.
- **Geometry:** simple shapes made from rectangles with a 2–3 px radius, straight lines and circles. One idea per icon: a page, a square, a speech bubble.
- **Optical size:** keep the shape inside a 17–18 px box on the 24 px grid, so icons sit level with 13–14 px text.
- **Labels:** every icon-only button has an `aria-label`. A text label sits next to the icon only where the action is primary (Export, Share); everything else is icon-only with a tooltip.

## Logo direction (proposal)

The logo is not designed yet. These are the constraints for it.

- **Wordmark first.** "Draftini" set in the interface typeface family at 600 weight, with slightly tight letter spacing (−1%). The account area sits at the top of the sidebar, so the logo belongs on the sign-in page, the favicon and exports, not in the app frame.
- **Mark.** If a symbol is needed, build it from the product's own idea: a page holding one square block. Make it with the same strokes and radii as the icon set, so it reads as part of the same family.
- **Color.** It must work in one color: `#e7e8ea` on `#0d0e10`, and `#111214` on white. The accent blue may fill the mark's square block, and nothing else.
- **Small sizes.** It must stay legible at 16 px (favicon). Test that size first.
- **Avoid:** gradients, glow, 3D, a pen nib or quill, a generic "D" in a rounded square, and serif type (unless the brand changes).

## Widgets

Widgets are blocks you can drag. Each widget owns its layout, so people don't push pixels around.

**Adding a widget:**
- Drag it from the right panel onto the page. A blue line shows where it will land, and the page edge highlights.
- Or click it (or press Enter on it) to add it below the cursor.
- Press Escape, or release outside the page, to cancel. The card returns to its slot.
- Dragging near the top or bottom edge of the page area scrolls the document.

**Moving and deleting widgets:**
- Hovering over a widget shows a small grab handle inside it. On a photo it sits in the top corner opposite the remove button. On callouts, checklists, quotes, headings and dividers it sits at the end of the first line (the right in left-to-right text, the left in right-to-left). Plain paragraphs have no handle, so typing stays uncluttered.
- Drag the handle to move the widget. The blue line shows where it will land, the widget fades while it is held, and a flat card follows the pointer with no tilt and no scaling.
- Drag it off the page (onto a side panel) to delete it. The card's border and icon turn red. A short "Block deleted" notice appears with an Undo button.
- Each photo has its own handle. Dragging one photo out of a side-by-side pair splits it into its own row, or pairs it with another single photo if dropped on one.
- Keyboard: Alt+Shift+↑ / ↓ moves the block that holds the cursor, paragraphs included.

**Photo widget:**
- It is a fixed 280 × 280 px square, always centered.
- Dropping a photo onto a photo that is alone in its row opens a "Place here" square on the left or right, depending on which half the pointer is over. Release to place the two side by side. The pair stays centered.
- A row holds at most two photos. Dropping onto a full row inserts a new row instead.
- Click a square to upload an image (cropped to fill). Hover to show the remove button. Removing the last photo removes the row.

## Linked text

Linked text keeps the same words in sync in several places, such as a client name, an address or a date. Copies are tied by a hidden ID, not by matching words, so identical text elsewhere stays independent.

- **Create:** click **+** next to "Linked text" in the right panel. If text is selected in the page, the selection becomes linked. Otherwise a new field is placed at the cursor and its text box in the panel is focused, ready to type.
- **Look:** linked text has a faint blue tint in the page. The panel icon is a small box with three dots inside, like a blank waiting to be filled (a placeholder, not a web link).
- **Edit:** type inside any copy in the page, or in the field's text box in the panel. Every copy updates as you type. Clearing the panel box restores the last text.
- **Add copies:** drag a row from the panel by its box icon into a sentence (a thin blue cursor shows the exact spot), or click the icon to insert a copy at the cursor. The ×2 shows how many copies exist.
- **See the connections:** putting the cursor in a copy, or hovering one in the page or in the panel, highlights every copy.
- **Unlink:** right-click a copy in the page and choose **Unlink** to turn just that copy into plain text. Right-click a row in the panel and choose **Unlink all copies** to unlink every copy.
- **Limits:** fields are plain text (formatting inside a field isn't kept), can't overlap or nest, and must sit within one paragraph. Deleting every character of a copy in the page removes that copy.
- **Storage:** each copy is `<span class="field" data-field="id">`. In the collaboration setup below, the value should live once in a shared map (`Y.Map`) keyed by field ID, with copies as inline nodes that hold only the ID, so concurrent edits to two copies merge into one value instead of conflicting.

## Pages

- **Size:** A4 sheets (210 × 297 mm, drawn at 794 × 1123 px) with 1-inch (96 px) margins, stacked with a 24 px gap like a print preview.
- **Automatic flow:** when a block would cross the bottom margin, it moves to the top of the next sheet. Sheets are added and removed as the document grows or shrinks.
- **Page break:** the toolbar button or Ctrl+Enter inserts a break after the current block, and everything after it starts on a new page. Like Word, the break itself is invisible: the page simply ends. Hovering the empty space where it sits shows a faint dashed line and the move handle, so it can still be moved or dragged off the page to delete it. Hovering the page-break button highlights every break in the document in blue, the same way hovering linked text highlights its copies.
- **How it works:** the document is still one editable column. Spacing is added above the first block of each page and is never saved, so the stored document stays clean.

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| Ctrl+Z | Undo, including widget inserts, moves and deletes |
| Ctrl+Y or Ctrl+Shift+Z | Redo |
| Left Ctrl + left Shift | Make the current paragraph left to right |
| Right Ctrl + right Shift | Make the current paragraph right to left |
| Alt+Shift+↑ / ↓ | Move the current block up or down |
| Ctrl+Enter | Insert a page break |
| Enter on a widget | Add it below the cursor |
| Escape | Cancel a drag, close a menu |

The direction shortcuts work like Word's on Windows. They fire when the two keys are released together with nothing else pressed, so Ctrl+Shift+Z still means redo. Shortcuts match physical keys (`event.code`), so they also work with a Hebrew keyboard layout. On a Mac, Cmd works in place of Ctrl for undo and redo.

## Languages and Hebrew

- **Interface language.** The picker at the bottom of the file panel switches the interface between English and עברית (Hebrew). Every interface string lives in `STRINGS` in `editor.html`. An element marked `data-i18n="key"` gets that key's text, and `data-i18n-attr="aria-label:key"` fills attributes. To add a language, add one more block of keys.
- **Direction and alignment controls.** The toolbar's two paragraph-mark buttons set a paragraph to left-to-right or right-to-left. The three alignment buttons align left, center or right. Both act on every paragraph or list item in the selection. A paragraph keeps an explicit direction once one is set. Without one, it follows its first strong letter.
- **Right to left.** Hebrew sets `dir="rtl"` on the page root, so the whole layout mirrors: files move to the right, widgets to the left, and the toolbar reverses. Back/forward-style icons (undo, redo, folder chevrons) flip. Symmetric icons don't.
- **Direction in documents is per paragraph.** Each block gets `dir="auto"`, so a Hebrew paragraph reads right to left and an English one left to right, in either interface language. Mixed lines such as "קובץ ה-PDF מצורף" stay in the right order. Titles and search fields work the same way.
- **CSS rule.** Use logical properties (`padding-inline-start`, `inset-inline-end`, `border-inline-start`, `text-align: start`), never `left`/`right`, so new components mirror for free. Photo rows are the one exception: they stay physically left-to-right so "drop on the left half" always means the left.
- **Type.** Inter has no Hebrew letters, so Hebrew falls back to the system font. For production, pair Inter with a Hebrew face of similar proportions (for example Rubik or Noto Sans Hebrew) and set it in the font stack.
- **Copy.** Hebrew interface text addresses the reader in the plural ("גררו", "התחילו"), which avoids choosing a gender.
- **Not covered yet:** the chosen language isn't remembered between visits, and dates and numbers aren't localized.

## Planned: comments

The toolbar's comment button does nothing in this draft. The intended behavior is modeled on Google Docs:

- **Accounts.** Comments are tied to signed-in accounts. Every comment shows its author's name and avatar and a timestamp. Viewers with comment access can comment but cannot edit text.
- **Placing.** Select text, or a widget such as a photo, and click the comment button (or press Ctrl/⌘ + Alt + M). The selection gets a soft highlight, and a comment card opens in a margin column to the right of the page, level with the highlight.
- **Threads.** Each comment is a thread that people can reply to. @mentioning a person notifies them.
- **Resolving.** Resolving hides the thread and its highlight. Resolved threads stay in a "Resolved" list and can be reopened. Only the author, the document owner or editors can resolve.
- **Anchors.** Comments stay attached to their text while others edit. If the anchored text is deleted, the thread moves to the list with a "text was deleted" note.
- **Storage.** In the collaboration setup below, comment threads live in a separate store (database rows with author IDs), not inside the document. The document only holds the anchor positions.

## Planned: export

Export offers PDF, Word (.docx) and Markdown. For now each option only shows a notice. PDF can render the page with the light page style. Word and Markdown should map each widget to its closest native equivalent: a photo row becomes a two-column table of images in Word and two images in Markdown.

## Research: several people editing the same document at once

**Goal:** two or more people type into the same document at the same time without losing edits or corrupting it, with as little custom code as possible.

### Why the simple approaches break

- **Save the whole document, last write wins.** Two people edit and the later save erases the earlier one. Edits are lost without anyone noticing.
- **Lock the document while someone edits.** No edits are lost, but only one person can work at a time. It is still a valid interim step (see below).
- **Send every keystroke and apply it as it arrives.** Positions drift. "Insert at character 120" means a different place once someone else has typed above it. This is the hard problem, and you should not solve it yourself.

### The standard answer: a CRDT, using Yjs

A CRDT (conflict-free replicated data type) is a data structure that every client edits locally. Changes merge automatically and always end in the same result, whatever order they arrive in. **Yjs** is the most widely used CRDT library for text editors. It brings:

- automatic merging of concurrent edits, including while someone is offline,
- *awareness*: live cursors, selections and who is online,
- *relative positions*: anchors that stay attached to text as it changes, which is what comments need,
- per-user undo that only undoes your own changes,
- ready-made bindings for the common editor frameworks.

### Recommended simple stack

1. **Editor: replace `contenteditable` + `execCommand` with Tiptap (built on ProseMirror).** The current editing code cannot be made collaborative. Each widget becomes a custom node: for example `photoRow` with up to two `photo` children, each holding an image URL. Tiptap's Collaboration extension binds the editor to a Yjs document (through `@tiptap/y-tiptap`, Tiptap's maintained fork of the y-prosemirror binding).
2. **Sync server, as a separate small service** (Streamlit can't host long-lived WebSocket rooms for this). Either:
   - **Python:** `pycrdt-websocket` (from the Jupyter / y-crdt projects) under an ASGI server such as FastAPI or Starlette. Each document is a "room" addressed by its URL path, and updates can be persisted to a file or database store. Earlier releases called themselves incubating, so check the current release notes before relying on it in production.
   - **Node:** `y-websocket`, or Hocuspocus (Tiptap's Yjs server), which adds auth hooks and database persistence out of the box.
   - **Hosted:** Liveblocks or Tiptap Cloud, if you'd rather not run a server at all. Both also offer comments.
3. **Persistence.** Store the Yjs document as a binary update in the database, and compact it into a single snapshot from time to time. Keep a rendered HTML or JSON copy for search, previews and export.
4. **Images.** Upload photos to object storage and keep only the URL in the document. Never put data URLs in the shared document: they bloat every sync.
5. **Auth.** The client connects with a short-lived token. The server checks it against the document's permissions before joining the room, and rejects writes from read-only users.

### Interim step if real-time is too much for v1

Use a soft lock: "Alex is editing — you're viewing". Store a version number with each save, and refuse a save whose version is stale (optimistic concurrency). No edits are lost, and moving to Yjs later doesn't change the data model much.

### Known pitfalls

- Custom nodes must serialize the same way in the editor and in Yjs. Tiptap has had issues with custom inline nodes and marks rendering inconsistently under collaboration, so test widgets with two browsers early.
- Undo must use the Yjs undo manager, not the browser's, or one person's undo can revert another person's typing.
- Comment anchors should use Yjs relative positions, not character offsets.

### Sources

- pycrdt-websocket: https://github.com/y-crdt/pycrdt-websocket and https://pypi.org/project/pycrdt-websocket/
- Tiptap collaborative editing with Hocuspocus: https://tiptap.dev/docs/hocuspocus/guides/collaborative-editing
- `@tiptap/y-tiptap` binding: https://socket.dev/npm/package/@tiptap/y-tiptap
- Yjs ProseMirror binding: https://github.com/yjs/docs/blob/main/ecosystem/editor-bindings/prosemirror.md
- Liveblocks with Tiptap (hosted option): https://liveblocks.io/docs/products/sync/text-editing/tiptap.md
- Custom-node rendering issue under collaboration: https://github.com/ueberdosis/tiptap/issues/4339

## Current limits of this draft

- No backend: documents, uploads and settings reset on reload.
- Share, Comment, the account menu and the Export formats are placeholders.
- Built for desktop widths (1180 px and up). Narrower screens are not designed yet.
- The sample account ("Alex Rivera") and documents are invented for the demo.
- Pages move whole blocks, not single lines: a paragraph that crosses the bottom margin moves to the next page in full, and a paragraph taller than a page overflows its sheet. Splitting a paragraph across pages needs a real layout engine.
