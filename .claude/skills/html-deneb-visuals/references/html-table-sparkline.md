# HTML: table with a trend in each row

One row for each store: revenue, how far from the target, and one small column for each month.

**Fields:** `dim_store[Store]`, `'Calendar'[Start of Month]`
**Measures:** `[Invoiced Revenue]`, `[Attainment (%)]`, `[Revenue Status]`

```dax
Store Table HTML =
VAR _cell = "<td style='padding:6px 12px;border-top:1px solid #DCE3EA"
VAR _firstMonth = MIN ( 'Calendar'[Start of Month] )
VAR _width =
    FORMAT ( 6 * ( DATEDIFF ( _firstMonth, MAX ( 'Calendar'[Start of Month] ), MONTH ) + 1 ), "0" )
VAR _rows =
    CONCATENATEX (
        FILTER ( VALUES ( dim_store[Store] ), NOT ISBLANK ( [Invoiced Revenue] ) ),
        VAR _share = [Attainment (%)]
        VAR _store =
            SUBSTITUTE ( SUBSTITUTE ( SUBSTITUTE ( dim_store[Store], "&", "&amp;" ), "<", "&lt;" ), ">", "&gt;" )
        VAR _months =
            ADDCOLUMNS ( VALUES ( 'Calendar'[Start of Month] ), "@Revenue", [Invoiced Revenue] )
        VAR _best = MAXX ( _months, [@Revenue] )
        VAR _columns =
            CONCATENATEX (
                FILTER ( _months, [@Revenue] > 0 ),
                VAR _height = ROUND ( DIVIDE ( [@Revenue], _best ) * 20, 0 )
                VAR _position = 6 * DATEDIFF ( _firstMonth, 'Calendar'[Start of Month], MONTH )
                RETURN
                    "<rect width='5' x='" & FORMAT ( _position, "0" )
                        & "' y='" & FORMAT ( 20 - _height, "0" )
                        & "' height='" & FORMAT ( _height, "0" ) & "'/>"
            )
        RETURN
            "<tr>"
                & _cell & "'>" & _store & "</td>"
                & _cell & ";text-align:right'>" & FORMAT ( [Invoiced Revenue], "#,0" ) & "</td>"
                & _cell & "'>"
                & IF ( ISBLANK ( _share ), "No target", FORMAT ( _share, "0%" ) & " " & [Revenue Status] )
                & "</td>"
                & _cell & "'><svg fill='#1F5FA8' height='20' width='" & _width & "'>" & _columns & "</svg></td>"
                & "</tr>",
        "",
        [Invoiced Revenue], DESC
    )
RETURN
    IF (
        ISBLANK ( [Invoiced Revenue] ),
        "<div style='font:13px Segoe UI,sans-serif;color:#3E4C59'>No data for this selection</div>",
        "<table style='font:13px Segoe UI,sans-serif;color:#1F2933;border-collapse:collapse;width:100%'>"
            & "<tr style='text-align:left;color:#3E4C59'><th style='padding:6px 12px'>Store</th>"
            & "<th style='padding:6px 12px;text-align:right'>Revenue</th>"
            & "<th style='padding:6px 12px'>Target</th><th style='padding:6px 12px'>By month</th></tr>"
            & _rows
            & "</table>"
    )
```

## Adapt it

- **Other rows:** change `dim_store[Store]` in the three places.
- **Only the first ones:** put `TOPN ( 10, VALUES ( dim_store[Store] ), [Invoiced Revenue] )` in place of `VALUES ( dim_store[Store] )`, inside `FILTER`.
- **The status in color:** add `;color:` and a **darker** tone to that cell. The colors of the theme are not readable as small text.

## Know that

- **The heights of two stores cannot be compared:** each one uses its own best month. They show the shape. The number is in the second column.
- A month with no sales leaves an empty space. The others stay in their place.
- The visual needs a filter of one or two years, or the columns do not fit.
- It calculates stores × months. Slow? Fewer rows, or the native table with an [SVG measure](./svg-measure.md).
- No sorting by clicking, and no selection. If people need that, it is the native table too.
- Start with one store selected. It is much easier to find a mistake.
