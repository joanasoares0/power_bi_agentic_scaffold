# HTML: table with a trend in each row

One row for each item (a store, a product, a region): the value, how far from the target, and one small column for each month.

**Replace:**

| In the template | With |
|---|---|
| `<Item>`, `<KPI>` in the name and in the two titles | The words the reader sees at the top of the columns |
| `'<Dim table>'[<Item>]` | The column with one value for each row |
| `[<Actual>]` | The measure to show |
| `[<Attainment>]` | Actual ÷ target, where 0.94 is 94% |
| `[<Status>]` | The measure with the status word |

`'Calendar'[Start of Month]` is from the `calendar-table` skill. Change it only if the calendar of the project is different.

```dax
<KPI> Table by <Item> HTML =
VAR _itemTitle = "<Item>"
VAR _valueTitle = "<KPI>"
VAR _cell = "<td style='padding:6px 12px;border-top:1px solid #DCE3EA"
VAR _firstMonth = MIN ( 'Calendar'[Start of Month] )
VAR _width =
    FORMAT ( 6 * ( DATEDIFF ( _firstMonth, MAX ( 'Calendar'[Start of Month] ), MONTH ) + 1 ), "0" )
VAR _rows =
    CONCATENATEX (
        FILTER ( VALUES ( '<Dim table>'[<Item>] ), NOT ISBLANK ( [<Actual>] ) ),
        VAR _share = [<Attainment>]
        VAR _item =
            SUBSTITUTE ( SUBSTITUTE ( SUBSTITUTE ( '<Dim table>'[<Item>], "&", "&amp;" ), "<", "&lt;" ), ">", "&gt;" )
        VAR _months =
            ADDCOLUMNS ( VALUES ( 'Calendar'[Start of Month] ), "@Value", [<Actual>] )
        VAR _best = MAXX ( _months, [@Value] )
        VAR _columns =
            CONCATENATEX (
                FILTER ( _months, [@Value] > 0 ),
                VAR _height = ROUND ( DIVIDE ( [@Value], _best ) * 20, 0 )
                VAR _position = 6 * DATEDIFF ( _firstMonth, 'Calendar'[Start of Month], MONTH )
                RETURN
                    "<rect width='5' x='" & FORMAT ( _position, "0" )
                        & "' y='" & FORMAT ( 20 - _height, "0" )
                        & "' height='" & FORMAT ( _height, "0" ) & "'/>"
            )
        RETURN
            "<tr>"
                & _cell & "'>" & _item & "</td>"
                & _cell & ";text-align:right'>" & FORMAT ( [<Actual>], "#,0" ) & "</td>"
                & _cell & "'>"
                & IF ( ISBLANK ( _share ), "No target", FORMAT ( _share, "0%" ) & " " & [<Status>] )
                & "</td>"
                & _cell & "'><svg fill='#1F5FA8' height='20' width='" & _width & "'>" & _columns & "</svg></td>"
                & "</tr>",
        "",
        [<Actual>], DESC
    )
RETURN
    IF (
        ISBLANK ( [<Actual>] ),
        "<div style='font:13px Segoe UI,sans-serif;color:#3E4C59'>No data for this selection</div>",
        "<table style='font:13px Segoe UI,sans-serif;color:#1F2933;border-collapse:collapse;width:100%'>"
            & "<tr style='text-align:left;color:#3E4C59'><th style='padding:6px 12px'>" & _itemTitle & "</th>"
            & "<th style='padding:6px 12px;text-align:right'>" & _valueTitle & "</th>"
            & "<th style='padding:6px 12px'>Target</th><th style='padding:6px 12px'>By month</th></tr>"
            & _rows
            & "</table>"
    )
```

## Adapt it

- **Other rows:** change `'<Dim table>'[<Item>]` in the two places, and the title.
- **Only the first ones:** put `TOPN ( 10, VALUES ( '<Dim table>'[<Item>] ), [<Actual>] )` in place of `VALUES ( '<Dim table>'[<Item>] )`, inside `FILTER`.
- **The status in color:** add `;color:` and a **darker** tone to that cell. The colors of the theme are not readable as small text.

## Know that

- **The heights of two rows cannot be compared:** each one uses its own best month. They show the shape. The number is in the second column.
- A month with no value leaves an empty space. The others stay in their place.
- The visual needs a filter of one or two years, or the columns do not fit.
- It calculates items × months. Slow? Fewer rows, or the native table with an [SVG measure](./svg-measure.md).
- No sorting by clicking, and no selection. If people need that, it is the native table too.
- Start with one item selected. It is much easier to find a mistake.
