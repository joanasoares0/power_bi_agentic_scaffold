# Template: HTML card (KPI and variance)

A measure that returns HTML for an HTML visual. Change only the measures, the label and the formats.

```dax
Revenue Variance Card HTML =
VAR _actual = [Invoiced Revenue]
VAR _target = [Revenue Target]
VAR _variance = [Revenue Variance]
VAR _color = [Revenue Status Color]
VAR _arrow = SWITCH ( TRUE (), _variance > 0, "▲", _variance < 0, "▼", "●" )
VAR _badge =
    IF (
        ISBLANK ( _target ) || ISBLANK ( _variance ),
        "<div style=""font-size:12px;color:#4B5563;margin-top:10px;"">No target for this selection</div>",
        "<div style=""display:inline-block;margin-top:10px;padding:4px 10px;border-radius:999px;"
            & "font-size:12px;font-weight:700;color:#111827;border:2px solid " & _color & ";"">"
            & _arrow & " " & FORMAT ( _variance, "+#,0;-#,0;0" )
            & " · " & FORMAT ( [Revenue Variance (%)], "+0.0%;-0.0%;0.0%" )
            & "</div>"
    )
RETURN
    "<div style=""font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border-radius:16px;"
        & "padding:18px 20px;box-shadow:0 6px 20px rgba(16,24,40,.08);display:inline-block;min-width:220px;"">"
        & "<div style=""font-size:12px;letter-spacing:.08em;color:#4B5563;font-weight:600;"">INVOICED REVENUE</div>"
        & "<div style=""font-size:34px;font-weight:700;color:#111827;line-height:1.1;margin:2px 0;"">"
        & IF ( ISBLANK ( _actual ), "No data", FORMAT ( _actual, "#,0" ) )
        & "</div>"
        & IF (
            ISBLANK ( _target ),
            "",
            "<div style=""font-size:12px;color:#4B5563;"">Target: " & FORMAT ( _target, "#,0" ) & "</div>"
        )
        & _badge
        & "</div>"
```

- Double quotes inside the HTML are written `""` in DAX.
- The status color is on the border, and the text stays dark, so that contrast does not depend on the color.
- Add the currency in the format (e.g. `"€ #,0"`), as defined in `CONVENTIONS.md`.
- The arrow shows direction; the color shows good or bad. For costs, a rise can be bad.
- Dark theme: background `#0F1420`, text `#E7EAF0`, stronger shadow.
- `FORMAT` is acceptable here because the result is text for display. Never use this measure in another calculation.
