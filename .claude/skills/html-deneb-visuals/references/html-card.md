# HTML: number with its target

Name, value, a bar that fills up to the target, and one sentence that says how it is going.

**Measures:** `[Invoiced Revenue]`, `[Revenue Target]`, `[Attainment (%)]`, `[Revenue Status]`, `[Revenue Status Color]`

```dax
Revenue Card HTML =
VAR _value = [Invoiced Revenue]
VAR _share = [Attainment (%)]
VAR _filled = FORMAT ( 100 * MIN ( MAX ( _share, 0 ), 1 ), "0" )
VAR _bar =
    "<div style='height:6px;background:#DCE3EA;margin:12px 0 8px'>"
        & "<div style='height:6px;width:" & _filled & "%;background:" & [Revenue Status Color] & "'></div></div>"
VAR _sentence =
    [Revenue Status] & ": " & FORMAT ( _share, "0.0%" ) & " of " & FORMAT ( [Revenue Target], "#,0" )
VAR _content =
    SWITCH (
        TRUE (),
        ISBLANK ( _value ), "<div>No data for this selection</div>",
        ISBLANK ( _share ), "<div style='margin-top:12px'>No target</div>",
        _bar & "<div>" & _sentence & "</div>"
    )
RETURN
    "<div style='font:13px Segoe UI,sans-serif;color:#3E4C59;background:#FFFFFF;padding:16px'>"
        & "<div>Invoiced Revenue</div>"
        & IF (
            NOT ISBLANK ( _value ),
            "<div style='font-size:32px;font-weight:600;color:#1F2933'>" & FORMAT ( _value, "#,0" ) & "</div>"
        )
        & _content
        & "</div>"
```

## Adapt it

- **Another KPI:** change the five measures and the name. Nothing else.
- **Currency and decimals:** in the two `FORMAT` of the values, as `CONVENTIONS.md` says.
- **Growth instead of target:** use the change as the sentence, and remove the bar. A bar cannot show a negative number.
- **Dark page:** change the four neutral colors. The status colors may need a lighter tone.

## Know that

- Above 100%, the bar is full and the sentence has the real value.
- HTML attributes use single quotes. Double ones would have to be written twice in DAX.
- The status color is only in the bar. The text stays dark, and is readable with any status.
