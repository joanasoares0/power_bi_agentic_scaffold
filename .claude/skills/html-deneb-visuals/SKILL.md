---
name: html-deneb-visuals
description: Creates Power BI visuals beyond the native ones from ready templates, using HTML measures for cards, variance cards, benchmark tables and sparklines in cells, and Deneb with Vega-Lite for bullet charts, progress rings and styled area or line charts. Use when the request mentions HTML measure, HTML Content, a nicer card, table with sparkline, traffic light, gauge, bullet chart, Deneb or Vega-Lite. For a custom composition with several zones, responsive layout or advanced interaction, use dashboard-premium-powerbi.
---

# HTML and Deneb visuals

Two parts:

- **The project contract:** palette, measures, row dimension and thresholds. It changes between projects.
- **The engine:** techniques, templates and safeguards. It stays the same.

> Names such as `[Invoiced Revenue]` or `dim_store[Store]` are **examples**. Use only fields and measures that exist. If in doubt, ask.

## Step 1: choose the technique

First ask whether a native visual with the theme is enough. If not:

| What is needed | Technique | Template |
|---|---|---|
| Card, KPI, variance card | **HTML** (DAX measure) | [html-card](./references/html-card.md) |
| Benchmark table, traffic light, sparkline in the cell | **HTML** | [html-table-sparkline](./references/html-table-sparkline.md) |
| Bullet chart: bar, target, scale | **Deneb** (Vega-Lite) | [deneb-bullet](./references/deneb-bullet.md) |
| Progress ring or half-moon | **Deneb** | [deneb-gauge](./references/deneb-gauge.md) |
| Area or line with gradient | **Deneb** | [deneb-area](./references/deneb-area.md) |
| Several zones, responsive layout, advanced interaction | **Deneb** (Vega) | `dashboard-premium-powerbi` |

- **Text, layout and traffic lights → HTML. Axes, arcs and graphic precision → Deneb.**
- If people need to click the visual to filter others, use Deneb or a native visual.
- Open the template **before** writing code.

## Step 2: fill in the contract

| Item | Where it comes from |
|---|---|
| Palette | The theme (`report-theme`). The templates use its placeholder colors |
| Font | `Segoe UI, system-ui, sans-serif`. **Never** load a font from a URL |
| Measures used | The catalog. If one is missing, create it first (`bus-matrix` → `dax-measures`) |
| Row dimension | E.g. `dim_store[Store]` |
| Thresholds | "Status thresholds" in `AGENTS.md` |
| Whether the visual is allowed | "Custom visuals" in `CONVENTIONS.md` |

Default tokens:

- Card `#FFFFFF` · strong text `#111827` · soft text `#4B5563` · track `#E5E7EB`
- Good `#1A9E6B` · attention `#C98A12` · bad `#D64545` · accent `#1F5FA8`
- Shadow `0 6px 20px rgba(16,24,40,.08)` · radius `16px`
- On a status-colored background, check the contrast of the text (4.5:1).

## Step 3: status and color measures

- A color measure returns a HEX value, for HTML and Deneb to use directly. Pattern in `dax-measures` (`references/dax-patterns.md`).
- **One place for each color:** change the measure, not every visual.
- The theme does not reach HTML. If the palette changes, update the color measures and the templates.
- Presentation measures go in the catalog with `Type = Presentation`, in their own folder, with no business rule inside: they only use other measures.

## Safeguards

- **Light:** short inline CSS. No `<script>`, external font or external image.
- **Self-contained:** a Deneb spec uses only `dataset`, never a URL.
- **Escape text** that comes from data before putting it in HTML: `&`, `<` and `>`. See the templates.
- **Never color alone:** always with a number, arrow or word.
- **Blank is not zero:** show a dash or "No data", without a status color.
- **Totals and ratios** come from measures, not from calculations inside the visual.
- **Privacy:** no rows about people.
- **Accessibility:** screen readers read little of these visuals. Fill in the alt text, and offer a native table when the exact values matter.
- **Third-party visuals:** the version, certification and administrator settings decide whether they work in the Service, in PDF export and when embedded. Test there.

## Gate: how to deliver

1. **Technique and reason,** in one sentence.
2. **Measures and fields:** which ones, whether they exist, and for Deneb, the exact names expected in the dataset.
3. **The code:** the complete DAX measure or the complete JSON.
4. **Checks:** one number against the reference, one item with no data, one filter, and the text size on the page.
5. **Not tested:** e.g. PDF, mobile, embedded.

- Improved a template while building? Suggest updating it in this skill.
