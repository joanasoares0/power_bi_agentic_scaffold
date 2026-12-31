# HTML: number with its target

Name, value, a bar that fills up to the target, and one sentence that says how it is going.

**Replace:** everything in `<...>` is in the name and in the first six variables. The rest of the measure does not change.

| In the template | With |
|---|---|
| `<KPI>` | The name of the KPI, in the measure name and in the title |
| `[<Actual>]`, `[<Target>]` | The measure to show, and its target |
| `[<Attainment>]` | Actual ÷ target, where 0.94 is 94% |
| `[<Status>]`, `[<Status Color>]` | The status word, and its color as `#RRGGBB` |

```dax
<KPI> Card HTML =
VAR _title = "<KPI>"
VAR _value = [<Actual>]
VAR _target = [<Target>]
VAR _share = [<Attainment>]
VAR _status = [<Status>]
VAR _color = [<Status Color>]
VAR _filled = FORMAT ( 100 * MIN ( MAX ( _share, 0 ), 1 ), "0" )
VAR _bar =
    "<div style='height:6px;background:#DCE3EA;margin:12px 0 8px'>"
        & "<div style='height:6px;width:" & _filled & "%;background:" & _color & "'></div></div>"
VAR _sentence =
    _status & ": " & FORMAT ( _share, "0.0%" ) & " of " & FORMAT ( _target, "#,0" )
VAR _content =
    SWITCH (
        TRUE (),
        ISBLANK ( _value ), "<div>No data for this selection</div>",
        ISBLANK ( _share ), "<div style='margin-top:12px'>No target</div>",
        _bar & "<div>" & _sentence & "</div>"
    )
RETURN
    "<div style='font:13px Segoe UI,sans-serif;color:#3E4C59;background:#FFFFFF;padding:16px'>"
        & "<div>" & _title & "</div>"
        & IF (
            NOT ISBLANK ( _value ),
            "<div style='font-size:32px;font-weight:600;color:#1F2933'>" & FORMAT ( _value, "#,0" ) & "</div>"
        )
        & _content
        & "</div>"
```

## Adapt it

- **Another KPI:** change the five measures, the title and the name. Nothing else.
- **Currency and decimals:** in the two `FORMAT` of the values, as `CONVENTIONS.md` says.
- **Growth instead of target:** use the change as the sentence, and remove the bar. A bar cannot show a negative number.
- **Dark page:** change the four neutral colors. The status colors may need a lighter tone.

## Know that

- Above 100%, the bar is full and the sentence has the real value.
- HTML attributes use single quotes. Double ones would have to be written twice in DAX.
- The status color is only in the bar. The text stays dark, and is readable with any status.
