# Template: benchmark table with sparkline (HTML)

One measure builds the whole table: header, one row per item and a monthly trend line in inline SVG.

```dax
Store Benchmark Table HTML =
VAR _rows =
    CONCATENATEX (
        VALUES ( dim_store[Store] ),
        VAR _actual = [Invoiced Revenue]
        VAR _target = [Revenue Target]
        VAR _variance = [Revenue Variance (%)]
        VAR _color = COALESCE ( [Revenue Status Color], "#6B7280" )
        VAR _name =
            SUBSTITUTE ( SUBSTITUTE ( SUBSTITUTE ( dim_store[Store], "&", "&amp;" ), "<", "&lt;" ), ">", "&gt;" )
        // Trend: monthly values scaled to a 100 x 30 box
        VAR _series =
            FILTER (
                ADDCOLUMNS ( VALUES ( 'Calendar'[Year Month Number] ), "@Value", [Invoiced Revenue] ),
                NOT ISBLANK ( [@Value] )
            )
        VAR _min = MINX ( _series, [@Value] )
        VAR _max = MAXX ( _series, [@Value] )
        VAR _count = COUNTROWS ( _series )
        VAR _points =
            CONCATENATEX (
                _series,
                VAR _month = 'Calendar'[Year Month Number]
                VAR _position = COUNTROWS ( FILTER ( _series, 'Calendar'[Year Month Number] <= _month ) )
                VAR _x = DIVIDE ( _position - 1, _count - 1, 0 ) * 100
                VAR _y = 29 - DIVIDE ( [@Value] - _min, _max - _min, 0.5 ) * 28
                RETURN FORMAT ( _x, "0" ) & "," & FORMAT ( _y, "0" ),
                " ",
                'Calendar'[Year Month Number], ASC
            )
        RETURN
            "<tr>"
                & "<td style=""padding:8px 10px;border-left:4px solid " & _color & ";font-weight:600;color:#111827;"">" & _name & "</td>"
                & "<td style=""padding:8px 10px;text-align:right;color:#111827;"">" & IF ( ISBLANK ( _actual ), "–", FORMAT ( _actual, "#,0" ) ) & "</td>"
                & "<td style=""padding:8px 10px;text-align:right;color:#4B5563;"">" & IF ( ISBLANK ( _target ), "–", FORMAT ( _target, "#,0" ) ) & "</td>"
                & "<td style=""padding:8px 10px;text-align:right;font-weight:600;color:#111827;"">" & IF ( ISBLANK ( _variance ), "–", FORMAT ( _variance, "+0.0%;-0.0%;0.0%" ) ) & "</td>"
                & "<td style=""padding:8px 10px;"">"
                & IF (
                    _count > 1,
                    "<svg width=""100"" height=""30"" viewBox=""0 0 100 30""><polyline fill=""none"" stroke=""#1F5FA8"" stroke-width=""2"" points=""" & _points & """/></svg>",
                    "–"
                )
                & "</td></tr>",
        "",
        [Invoiced Revenue], DESC
    )
RETURN
    "<div style=""font-family:Segoe UI,system-ui,sans-serif;""><table style=""width:100%;border-collapse:collapse;font-size:13px;"">"
        & "<thead><tr style=""color:#4B5563;font-size:12px;text-align:right;"">"
        & "<th style=""text-align:left;padding:6px 10px;"">Store</th><th style=""padding:6px 10px;"">Actual</th>"
        & "<th style=""padding:6px 10px;"">Target</th><th style=""padding:6px 10px;"">Variance</th>"
        & "<th style=""text-align:left;padding:6px 10px;"">Trend</th></tr></thead><tbody>"
        & _rows
        & "</tbody></table></div>"
```

- Test with **one item** first, then release them all.
- Each trend has its own scale: it shows the shape, not the size. Do not compare heights between rows.
- Each row recalculates the series. With many items or months, limit to a Top N.
- `Year Month Number` comes from the `calendar-table` skill.
- Escape every text that comes from data, as in `_name`.
- Order: the last argument. Here, from the largest to the smallest.
