# Template: SVG measure in a native table or matrix

A measure that returns a small image, shown by a **native** visual: table, matrix, card or image. **No custom visual is needed**, so it also works where the administrator blocks them.

Bar = actual, vertical line = target, one per row.

**Replace:**

| In the template | With |
|---|---|
| `<KPI>`, `<Item>` in the measure name | The name of the KPI and of the row field |
| `[<Actual>]`, `[<Target>]` | The measure to show, and its target |
| `[<Status Color>]` | The measure that returns the status color as `#RRGGBB` |
| `'<Dim table>'[<Item>]` | The column in the rows of the visual |

```dax
<KPI> Bar by <Item> SVG =
VAR _actual = [<Actual>]
VAR _target = [<Target>]
VAR _color = COALESCE ( [<Status Color>], "#66717D" )
// Same scale for every row: the largest actual or target among the visible items
VAR _max =
    MAXX (
        ALLSELECTED ( '<Dim table>'[<Item>] ),
        MAX ( [<Actual>], [<Target>] )
    )
VAR _barWidth = FORMAT ( ROUND ( DIVIDE ( MAX ( _actual, 0 ), _max, 0 ) * 100, 0 ), "0" )
VAR _targetX = FORMAT ( ROUND ( DIVIDE ( _target, _max, 0 ) * 100, 0 ), "0" )
VAR _targetLine =
    IF (
        NOT ISBLANK ( _target ),
        "<rect x='" & _targetX & "' y='2' width='2' height='16' fill='#1F2933'/>"
    )
VAR _svg =
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 104 20'>"
        & "<rect x='0' y='6' width='100' height='8' rx='2' fill='#DCE3EA'/>"
        & "<rect x='0' y='6' width='" & _barWidth & "' height='8' rx='2' fill='" & _color & "'/>"
        & _targetLine
        & "</svg>"
RETURN
    IF (
        ISINSCOPE ( '<Dim table>'[<Item>] ) && NOT ISBLANK ( _actual ),
        // In an address, # starts another part and cuts the image. %23 is the same character, written safely
        "data:image/svg+xml;utf8," & SUBSTITUTE ( _svg, "#", "%23" )
    )
```

## To make it show as an image

1. **Data category `Image URL`** on the measure (`dataCategory: ImageUrl` in TMDL). Without it, the cell shows the code as text.
2. In the visual: **Format → Image size**, e.g. height 20 and width 104. The size is the same for every image column of that visual.
3. In an **image** visual or in the **card**, choose the measure as the source of the image.

## Rules

- **Inside the SVG, single quotes** for attributes. Write colors as `#RRGGBB`, and keep the `SUBSTITUTE` at the end: with a plain `#`, browsers can cut the image there.
- **Whole numbers for coordinates,** through `FORMAT ( ..., "0" )`. In some languages the decimal separator is a comma, which breaks the drawing.
- **Totals:** the `ISINSCOPE` leaves them blank. Without it, the total row draws a full bar and says nothing. In a matrix with several levels, the scale needs one maximum per level.
- **One measure per row field.** The scale is for the column chosen in `'<Dim table>'[<Item>]`: in a table by another column, it would be wrong. Put the field in the name.
- **Negative values** show an empty bar. If they matter, use a chart with the zero in the middle.
- **The number goes next to it,** in its own column. The image has no tooltip or selection, and screen readers do not read it. Fill in the alt text of the visual.
- **Trend:** one `<rect>` for each month, as in [html-table-sparkline](./html-table-sparkline.md). With many points, a single `<polyline>` with all of them makes a shorter text.
- **Escape text** that comes from data, as in the HTML templates.
- **It runs once per cell.** Keep the calculation in base measures. Avoid `NOW` and `TODAY` here.
- **Long text fails:** Microsoft gives about 32,000 characters as the practical limit of a text value. Test `LEN` on the longest row.
- In the catalog: `Type = Presentation`, as with the color measures.

Test in Desktop **and** in the Service, with one item, with an item with no target and with the total row.
