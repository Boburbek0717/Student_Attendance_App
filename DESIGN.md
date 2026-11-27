---
name: SAT Factory Portfolio
description: The tutor's CV and his students' results, set as an official academic record on white paper with one registry-blue ink.
colors:
  paper: "#ffffff"
  ink: "#16191d"
  ink-soft: "#4b5058"
  rule: "rgb(22 25 29 / 0.16)"
  track: "rgb(22 25 29 / 0.1)"
  registry-blue: "#1f3c88"
  blue-wash: "rgb(31 60 136 / 0.06)"
typography:
  figure:
    fontFamily: "Source Serif 4, Charter, Iowan Old Style, Georgia, serif"
    fontSize: "clamp(4.5rem, 2rem + 8vw, 9rem)"
    fontWeight: 400
    lineHeight: 0.95
    letterSpacing: "-0.03em"
    fontFeature: "lnum, tnum"
  display:
    fontFamily: "Source Serif 4, Charter, Iowan Old Style, Georgia, serif"
    fontSize: "clamp(2.5rem, 1.4rem + 4.4vw, 5rem)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Source Serif 4, Charter, Iowan Old Style, Georgia, serif"
    fontSize: "clamp(1.5rem, 1.2rem + 1vw, 2rem)"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  lead:
    fontFamily: "Source Serif 4, Charter, Iowan Old Style, Georgia, serif"
    fontSize: "clamp(1.25rem, 1.05rem + 0.6vw, 1.5rem)"
    fontWeight: 400
    lineHeight: 1.45
  body:
    fontFamily: "Public Sans, Segoe UI, Arial, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Public Sans, Segoe UI, Arial, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 600
    lineHeight: 1.2
rounded:
  none: "0px"
spacing:
  gutter: "clamp(20px, 4vw, 48px)"
  column-gap: "24px"
  row: "14px"
  section-top: "28px"
  container: "1200px"
  measure: "68ch"
components:
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0 18px"
    height: "44px"
  button-outline-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  button-solid:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0 18px"
    height: "44px"
  button-solid-hover:
    backgroundColor: "{colors.registry-blue}"
    textColor: "{colors.paper}"
  nav-link:
    textColor: "{colors.ink}"
    padding: "10px 0"
  nav-link-current:
    textColor: "{colors.registry-blue}"
  score-scale:
    backgroundColor: "{colors.track}"
    height: "6px"
---

# Design System: SAT Factory Portfolio

## Overview

**Creative North Star: "The Academic Record"**

The public portfolio reads as an official academic record, in the manner of a European Diploma Supplement or a university transcript: every claim is an entry, and its evidence sits beside it. White record paper, near-black ink and a single registry-blue ink that marks only the entry in focus. Hierarchy comes from type size, ruled lines and a strict twelve-column grid, never from colour fields, cards or shadows.

Density is that of a well-set document: generous section spacing (56-96px between sections), tight ruled tables inside them, prose held to a 68-character measure. Two figures, the SAT total and the IELTS band, are set at monumental serif size; everything else is quiet. A margin column of short definitions explains terms the reader may not know. Every SAT score, the holder's and the students', is drawn on one shared 400-1600 scale as a thin bar.

The world replaces an earlier dark navy "score-report stationery" look entirely; only the SF monogram logo and the facts were carried over. It covers the public pages only: the homepage, the results page and the one-page resume (plus its printed PDF). The course portal (dashboards, practice, login) still runs on `app/static/style.css` and is outside this system; its screenshots appear on the homepage as product evidence, not as part of the world.

**Key Characteristics:**
- Two inks plus one: near-black on white, registry blue reserved for the entry in focus.
- Serif (Source Serif 4) for the name, headings, lead and figures; sans (Public Sans) for data, prose and labels; tabular figures in every number column.
- Ruled tables and heavy 2px section rules instead of containers.
- One shared 400-1600 scale for every SAT score.
- A margin column of definitions beside the headline figures.
- Square corners everywhere; no shadows; no JavaScript.

## Colors

A document palette: white paper, near-black ink, a softer ink for secondary text, hairline rules, and one restrained registry blue.

### Primary
- **Registry Blue**: the only colour. It marks the holder's own SAT figure and his own scale bar, his mark on every student's scale, links, the current nav item, the focus ring, the text selection, and the results row under the pointer (name, total and bar turn blue on hover). Its pale wash exists as a token but is not used on the current pages.

### Neutral
- **Record Paper**: the page and resume sheet ground. Nothing sits on a tinted surface.
- **Record Ink**: headings, body text, table headers, the heavy section rules, outlined button stroke, the fill of students' score bars.
- **Soft Ink**: role lines, captions, summaries, margin-note definitions, table column headers, dates on the resume.
- **Hairline Rule**: table row dividers, the bar's bottom border, the margin column's left rule, image borders, the resume sheet's on-screen edge.
- **Scale Track**: the empty part of every 400-1600 bar.

### Named Rules
**The Entry in Focus Rule.** Blue marks only what the reader should look at now: the holder's own score, a link, the current page, the hovered row, the focused control. Never use it for decoration, section backgrounds or headings.

**The Two Inks Rule.** Every other mark on the page is ink or soft ink on white. No secondary accent, no tinted panels, no gradients.

## Typography

**Display Font:** Source Serif 4 (with Charter, Iowan Old Style, Georgia), self-hosted, weights 400-600
**Body Font:** Public Sans (with Segoe UI, Arial), self-hosted, weights 400-600

**Character:** A bookish transitional serif for the name, headings and figures, against a plain government-document sans for data and prose; together they read as a printed record rather than a web product.

### Hierarchy
- **Figure** (400, clamp 4.5-9rem, 0.95): the two headline scores only (SAT total, IELTS band). Lining tabular numerals, tight tracking. The SAT figure is blue.
- **Display** (600, clamp 2.5-5rem, 1.02): the holder's name, or the page title on the results page. Balanced wrapping.
- **Headline** (600, clamp 1.5-2rem, 1.2): section headings ("Record", "My students' results").
- **Lead** (serif 400, clamp 1.25-1.5rem, 1.45, max 40ch): the one-sentence introduction beside the name. The same serif at 1.0625rem sets students' quotes.
- **Body** (400, 1.0625rem, 1.6): prose and table cells; prose held to 68ch.
- **Label** (600, 0.875rem): figure labels, margin-note terms, buttons. At 400 weight the same size sets captions, role lines and table column headers in soft ink. Sentence case throughout; no uppercase tracking.

### Named Rules
**The Tabular Figures Rule.** Every number that sits in a column or is compared (scores, totals, dates) uses tabular numerals.

**The Serif Is for Names and Numbers Rule.** Serif carries the name, headings, the lead, quotes and the scores; data, prose and labels stay in Public Sans.

## Layout

A single centred column of 1200px max with a fluid gutter (20-48px). Inside it, a twelve-column grid with 24px column gaps governs the record header (name in columns 1-7, lead in 8-12), the figures band (SAT in 1-4, IELTS in 5-7, margin notes in 8-12), section heads (heading in 1-6, summary in 8-12) and the teaching section (prose 1-6, photograph 8-12). Column 7 stays empty as the gutter between entry and margin.

Sections are separated by a 2px ink rule with 28px above the heading and 56-96px of space after. Below 900px the margin column drops beneath the figures with a top rule instead of a left rule, and all split heads stack. Below 640px the nav wraps to its own line, the figures stack, the results table hides its two section columns and shows the split as a soft line under the name instead, and the ledger table stacks its label above its value.

### Resume sheet
The resume is a 210mm A4 sheet (18mm 17mm 15mm padding, 10.5pt type) with a main column and a 58mm side column 10mm apart. On screen it carries a hairline edge; on phones it reflows to one column at 24px 20px padding.

### Print
`@page` is A4 with zero margin. Print hides the bar, the download action, the demo notice and the skip link, removes the sheet edge, sets the sheet to exactly 210mm with no minimum height, keeps it from breaking, and prints links as plain ink. The resume must stay on one A4 page; any addition to it has to fit inside that sheet.

## Elevation & Depth

Flat. There are no shadows anywhere in the world. Depth and grouping come from ruled lines in three weights: the 2px ink rule that opens each section and the footer, the 1px ink rule under table headers, and the hairline rule between rows, around images and beside the margin column.

### Named Rules
**The Ruled Not Raised Rule.** Group content with a rule and spacing, never with a card, a tinted panel or a shadow.

## Shapes

Square. Every corner is 0px, including buttons, images, the resume sheet and the expandable quote. Lines are the only recurring geometry: horizontal rules across the grid, one vertical rule for the margin column, and the 6px-tall scale bars.

## Components

### Buttons
Plain, outlined, document-like.
- **Shape:** square corners (0px), 1px ink border, 44px minimum height, 18px horizontal padding, label type.
- **Outline (default):** transparent with ink text; on hover it fills with ink and the text turns white (150ms ease on background and colour).
- **Solid:** ink fill, white text; on hover it turns registry blue. Used for the resume page's single "Download resume (PDF)" action.
- **Focus:** 2px registry-blue outline, 3px offset, on every focusable element.

### Navigation
The top bar holds the SF logo (40px) with the holder's name in 600 serif, a row of small sans links in ink, and one outlined button at the end. Links carry 10px vertical padding for touch; hover and the current page turn blue and underline. A hairline rule closes the bar. The footer repeats the name in serif, a link row, and the permissions and photo credit in soft ink, under a 2px ink rule.

### Links
Registry blue, 1px underline at 0.2em offset; hover thickens the underline to 2px.

### Score Scale (signature)
An inline SVG bar, 6px tall, drawn from 400 to 1600 across the full cell width: a pale track, an ink fill for the student's total, and a 4-unit blue tick at the holder's own score. The holder's own bar fills in blue. It is sized only by SVG attributes, so it needs no inline style under the CSP. Every SAT total on the site uses this one scale; never draw a second scale.

### Results Table (signature)
A ruled table ranked by total: student name in 600 weight, the two section scores right-aligned in tabular figures, and a total column with the serif total above its scale bar. The caption sits below in soft ink and explains the bar and the blue mark. Hovering a row turns its name, total and bar blue. On the results page each row can carry a soft-ink note or an "In their own words" disclosure (blue underlined summary, 44px target) that opens the student's quote in serif.

### Ledger Table
The "Record" entries: a 11rem bold label column and a value column, hairline rows, no header. Stacks on phones.

### Margin Notes
A definition list beside the figures: term in 600 ink, definition in soft ink at label size, 16px between entries, left hairline rule.

### Plates
Photographs and product screenshots sit in a hairline border with a soft-ink caption 8px below; no corners, no shadow.

## Do's and Don'ts

### Do:
- **Do** keep registry blue to the entry in focus: the holder's own score, links, the current page, hovered rows and focus.
- **Do** draw every SAT score on the one shared 400-1600 scale.
- **Do** set every compared number in tabular figures.
- **Do** separate sections with the 2px ink rule and group rows with hairlines.
- **Do** hold prose to 68ch and keep the lead beside the name in columns 8-12.
- **Do** keep the public pages free of JavaScript and inline style attributes: the CSP is `default-src 'self'`, so any styling goes in `portfolio.css` and any sizing in SVG attributes.
- **Do** keep the resume on one A4 page in print.

### Don't:
- **Don't** add a second accent colour, tinted panels or gradients.
- **Don't** use cards, shadows or rounded corners.
- **Don't** put a small uppercase label above a heading; headings stand alone.
- **Don't** load fonts or assets from third-party hosts; fonts are self-hosted in `app/static/fonts/`.
- **Don't** apply this system to the course portal pages, which still use `app/static/style.css`.
