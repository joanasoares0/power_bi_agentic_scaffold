---
name: report-theme
description: Creates and applies the JSON theme of a Power BI report (colors, fonts, background, borders and the "label or axis, never both" standard), registering it in the PBIR. Use whenever the request involves theme, visual identity, report colors, palette, fonts or "make the report look like the company". Never format visual by visual, formatting comes from the theme.
---

# Report theme

The report has a single visual identity, and it lives in one file: the JSON theme. The `visual.json` files hold fields and position. Color, font, background and border come from the theme.

- **Never format visual by visual.** If a visual needs a different color or font, first ask whether the change should apply to all of them (in which case it goes in the theme).
- **Label or axis, never both.**
  - Line: axis and gridlines, no labels.
  - Column and bar: data labels, no value axis.
- **Color has meaning.** Green (`good`), amber (`neutral`) and red (`bad`) are only for good, attention and bad (e.g. % of target). Never as a series color.
- **Do not use third-party logos or names.** A reference site can inspire the identity, but only what belongs to the project's company goes in the report.

- **Which chart, layout or page to use** is decided in the spec, with the report rules in `team-practices`. This skill only covers the theme.

## The identity (tokens)

The included `report-theme.json` uses a **neutral placeholder palette**. Replace it with the project's brand (Step 1) and keep this table up to date.

| Token | Placeholder color | Where it comes from | Use in the theme |
|---|---|---|---|
| Primary | `#1F5FA8` | Logo and most used color in the brand's CSS | 1st data color, table accent, links |
| Dark | `#14365F` | Dark brand tone | Card values, gradient maximum |
| Light | `#E3EEF9` | Light brand tone | Gradient minimum, neutral background |
| Accent | `#0E86B4` | Secondary brand color, darkened if needed for contrast ≥ 3:1 on white | 3rd data color |
| Text | `#111827` / `#1F2937` / `#374151` | Text greys | Text, titles, labels |
| Page background | `#F4F7FB` | Derived from Primary | Page background; visuals in white on top |

- **Fonts:** **Segoe UI Semibold** (titles and values) and **Segoe UI** (text). Do not use other fonts in the theme unless the brand has an equivalent system font.
- **Data palette (in this order):** `#1F5FA8` blue · `#C8601A` orange · `#0E86B4` cyan · `#14365F` dark blue · `#7A6FBE` violet · `#6B7280` grey · `#2F8F7A` teal · `#A0781A` mustard.
- The first two colors are opposites on purpose: in a chart with two series (e.g. Invoiced vs Received), they are never confused.

## Step 1: define or change the identity

Do this step on a new project, or when another identity is requested (website, brand manual, another company).

1. Download the site's HTML and look for `:root { --color... }`, `<link rel="stylesheet">` and Google Fonts. Download the main CSS. If there is a brand manual, it takes priority.
2. Count the colors in the CSS (`#hex` and `rgb`) and find the dominant color of the logo. The brand color is the one that appears in both.
3. Fill in the token table above (Primary, Dark, Light, Accent, Text, Background) and **show it before generating**.
4. Check the contrast of each data color against the white background: **minimum 3:1**. If it does not pass, darken the tone and say which one changed.
5. Fonts: replace web fonts with Segoe UI (or another system font) and say so.

## Step 2: generate the theme

Start from `report-theme.json`, in this folder. Change only the token values and the `name`. Keep the structure:

- `dataColors`: 8 colors, the primary first.
- `good` / `neutral` / `bad`: sentiment only.
- `textClasses`: `callout` (card value), `title`, `header`, `label`.
- `visualStyles`: `*` (title, white background, grey border with radius 10, no shadow), `page` (background), and the label **or** axis standard by chart type.

**Before moving on, check:**

- Text contrast of at least **4.5:1** on its background (3:1 for large text), including labels and the page background.
- The first data colors can be told apart with color blindness.
- The wildcard `*` applies to **every** visual. Its padding and background can create scrollbars in text boxes and white edges in cards: add exceptions by type (`textbox`, card, table) when needed.
- The filter pane does not follow the general colors. To style it, define `outspacePane` and `filterCard` (states `Available` and `Applied`) under `visualStyles` → `page`.

**Dark theme:** it is not just inverting colors.

- Define page background, visual background, text, gridlines, borders and filter pane.
- Adjust the data colors to stand out on the dark background, and measure every contrast again.
- In tables and matrices, the style preset can keep the cells white: check them.

## Step 3: register the theme in the PBIR

**Power BI Desktop must be closed.** In the snippets below, `ProjectTheme.json` is an example file name.

1. Copy the theme to `<Report>.Report/StaticResources/RegisteredResources/ProjectTheme.json` (create the folder if it does not exist).
2. In `definition/report.json`, inside `themeCollection`, add (keeping `baseTheme` as it is):

```json
"customTheme": {
  "name": "ProjectTheme.json",
  "reportVersionAtImport": { "visual": "2.15.0", "report": "3.4.0", "page": "2.3.1" },
  "type": "RegisteredResources"
}
```

   - The versions above are examples: copy `reportVersionAtImport` from the `baseTheme` of the file itself.

3. In `resourcePackages`, add a second package (without touching `SharedResources`):

```json
{
  "name": "RegisteredResources",
  "type": "RegisteredResources",
  "items": [
    { "name": "ProjectTheme.json", "path": "ProjectTheme.json", "type": "CustomTheme" }
  ]
}
```

   - If a `RegisteredResources` package already exists (e.g. with images), add the item to it instead of creating another one.
   - If a `customTheme` already exists, replace the old one and delete the old file from `RegisteredResources`.

4. Check that `report.json` is still valid JSON. Broken JSON = blank report.

**Shortcut without editing files:** in Desktop, **View → Themes → Browse for themes** and choose the theme file. On save, Desktop writes the same two snippets above.

## Step 4: the gate

1. Show the diff: the new file in `RegisteredResources/` and the changes in `report.json`. **No `visual.json` may appear in the diff**, except for fixed colors approved in "Changing the theme of an existing report".
2. Open the PBIP in Desktop and check:
   - [ ] Page background in the Page background token, white visuals with rounded borders
   - [ ] 1st chart series in the Primary color
   - [ ] Line chart with axis and no labels; column/bar with labels and no axis
   - [ ] Card values in the Dark color, Segoe UI Semibold
   - [ ] In **View → Themes**, the theme appears with the project's name
3. Commit: `:bar_chart: report(theme): add project theme`.

## Changing the theme of an existing report

1. Capture every page before.
2. Look for fixed colors (`#hex`) in the report files: shapes, buttons, text boxes, backgrounds and gradients do **not** change with the theme.
3. Make a table **old color → new color** and get it approved.
4. Change the theme. Replace the fixed colors only in the approved places: this is the one case where `visual.json` files may appear in the diff.
5. Check that conditional formatting still means the same.
6. Capture every page and compare.

- If the new theme does not appear, it may be cached: give the file a new name and update its registration.

## HTML and Deneb visuals

- The theme does **not** reach HTML measures. When the palette changes, update the color measures and the HTML templates (`html-deneb-visuals`).
- Deneb follows the theme only where the spec uses `pbiColor` (`dashboard-premium-powerbi`).

## Cautions

- **Formatting on the visual beats the theme.** If a visual did not change with the theme, look for `objects` or `visualContainerObjects` in its `visual.json` and remove the local formatting (keep only what is content, such as the title text).
- **Do not edit the theme with Desktop open.** On save, Desktop overwrites it.
- **A new color is a brand decision, not a chart decision.** Change it in the theme and in this skill's token table, never in a single visual.
