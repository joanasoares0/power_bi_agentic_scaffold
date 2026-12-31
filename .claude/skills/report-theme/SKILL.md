---
name: report-theme
description: Defines the look of a Power BI report in one JSON theme (palette, fonts, backgrounds, borders, defaults for each chart type), applies it to a PBIR report and checks its contrast. Use for a theme, brand colors, fonts, a dark version, "make it look like our company", inconsistent formatting between visuals, or a visual that ignores the theme.
---

# Report theme

Colors and fonts are decided once, in the theme. Visuals only say which data they show and where they are. Then a new brand color is one change, not two hundred.

This skill does not choose charts or layouts: that is in the report rules of `team-practices`.

## Three rules

1. **Nothing is formatted by hand.** If one visual needs something different, ask whether all of its type do. The answer is almost always the theme.
2. **A value is written or read on an axis, not both.** Bars and columns have the number on them and no value axis. Lines have an axis and light gridlines, and no numbers.
3. **Green, amber and red mean good, attention and bad.** They never identify a product or a region.

The theme uses only what belongs to the company. Another website can inspire it, but its logo and name stay out.

## What wins over what

Each level replaces the one above it:

| Level | Where | Use it for |
|---|---|---|
| 1. Power BI and base theme | – | – |
| 2. Theme, all visuals | `visualStyles` → `*` | Titles, background, border, spacing |
| 3. Theme, one type | `visualStyles` → e.g. `lineChart` | Axis, labels |
| 4. The visual | `visual.json` | Only what cannot be general |

**A visual ignores the theme?** It has level 4 formatting. Look for `objects` and `visualContainerObjects` in its `visual.json`, and remove colors and fonts. Keep content, such as the title.

## 1. Define the identity

`report-theme.json`, in this folder, works as it is, with neutral colors. For a project, fill in this table first. **Get it approved before generating anything**, and then keep it here.

| Role | Included value | Used for |
|---|---|---|
| Brand | `#1F5FA8` | First series, links, table accents |
| Brand, dark | `#14365F` | Big numbers, end of gradients |
| Brand, light | `#E3EEF9` | Start of gradients, soft areas |
| Contrast | `#C8601A` | Second series: far from the brand color, so that two lines are never confused |
| Ink | `#1F2933` titles, `#3E4C59` text, `#66717D` secondary | Text |
| Paper | `#F4F7FB` page, `#FFFFFF` visuals, `#DCE3EA` lines | Backgrounds and borders |
| Good, attention, bad | `#1A9E6B`, `#C98A12`, `#D64545` | Status, as fill or icon. For small text on white, use a darker tone: the first two do not reach 4.5 : 1. The measures of `dax-patterns.md` and the HTML and Deneb templates use the same values |

**Where to find a brand:** the brand manual, if there is one. If not, the logo and the website: open its stylesheet and see which colors it repeats. The color that is both in the logo and in the buttons is usually the one.

**Series colors** after the first two: `#0E86B4`, `#7A6FBE`, `#2F8F7A`, `#A0781A`, `#6B7280`, `#14365F`. If a chart needs more than five, the problem is the chart.

**Fonts:** Segoe UI and Segoe UI Semibold. A web font only appears on computers that have it, so replace it with one from the system and say so.

## 2. Check before applying

| Check | Minimum |
|---|---|
| Text on its background, labels included | 4.5 : 1 (3 : 1 for large numbers) |
| Series on the background of the visual | 3 : 1 |
| The first series next to each other, for someone who is color-blind | Different in lightness, not only in color |
| Status | Always with a word or icon too |

A color that fails gets darker until it passes. Say which one changed: the brand owner will notice.

**What the theme does not solve alone:**

- `*` reaches **every** visual. Its padding can put a scrollbar in a text box, and its background a white frame in a card. Add an exception for that type.
- The filter pane has its own settings: `outspacePane` and `filterCard`, under `page`. `filterCard` has two states, `Available` and `Applied`.
- **A dark theme is a second theme,** not the first with the colors swapped. Choose page, visual, text, lines and series again, and measure them again. Look at tables and matrices one by one: their style can keep white cells.

## 3. Apply it to the report

**The easy way:** in Desktop, **View → Themes → Browse for themes**, then save.

**In the files, with Desktop closed.** `ProjectTheme.json` is an example name.

1. Copy the theme to `<Report>.Report/StaticResources/RegisteredResources/ProjectTheme.json`.
2. In `definition/report.json`, say that it exists and that it is in use:

```json
{
  "themeCollection": {
    "customTheme": {
      "name": "ProjectTheme.json",
      "type": "RegisteredResources",
      "reportVersionAtImport": "<copy the value from baseTheme, in this same file>"
    }
  },
  "resourcePackages": [
    {
      "name": "RegisteredResources",
      "type": "RegisteredResources",
      "items": [
        { "name": "ProjectTheme.json", "path": "ProjectTheme.json", "type": "CustomTheme" }
      ]
    }
  ]
}
```

- This shows only what to **add**. `baseTheme`, the package `SharedResources` and everything else stay.
- If there is already a package `RegisteredResources`, add the item to it. If there is already a `customTheme`, replace it and delete its old file.
- Two mistakes stop the report from opening: invalid JSON, and a file that is registered and does not exist. Check both.

## 4. Change the theme of a report in use

Shapes, buttons, text boxes and gradients often have a fixed color, and the theme does not reach them.

1. Capture every page.
2. Search the report for `#` colors, and make a list: **old color → new color → where**. Get it approved.
3. Apply the theme, and then only the approved replacements.
4. Look at the conditional formatting: does each color still mean the same?
5. Capture again and compare, page by page.

If nothing changes, Desktop may be using a saved copy: change the name of the file and its registration.

**HTML and SVG measures** have their own colors: update them too (`html-deneb-visuals`). **Deneb** only follows the theme where its code uses `pbiColor`.

## Gate: how to deliver

1. Show the diff: a new file in `RegisteredResources/` and a few lines in `report.json`. A `visual.json` only appears if its replacement was approved.
2. Ask the person to open the project and look at:
   - [ ] the theme name, in **View → Themes**;
   - [ ] a line chart (axis, no numbers) and a bar chart (numbers, no axis);
   - [ ] a chart with two series;
   - [ ] a card, a table, a text box and the filter pane.
3. Suggest the commit: `:bar_chart: report(theme): add project theme`.
