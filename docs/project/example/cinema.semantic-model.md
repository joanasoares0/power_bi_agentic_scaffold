> **Example.** See the [note in the index](README.md). Generated on 2027-01-08, from commit `4e1f0ac`.

# cinema

Covers ticketing, screenings, sales at the bar and the budget. It does not say what someone who saw a given film bought at the bar: the tills do not record it.

- **Folder:** `src/cinema.SemanticModel`
- **Storage mode:** Import
- **Used by:** [cinema-performance](cinema-performance.report.md)
- **State:** deployed to `WORKSPACE_DEV` on 2026-12-18

## Tables

```mermaid
erDiagram
    Calendar ||--o{ fact_tickets : "Cinema Day"
    Calendar ||..o{ fact_tickets : "Purchase Date (inactive)"
    Calendar ||--o{ fact_screenings : "Cinema Day"
    Calendar ||--o{ fact_concessions : "Cinema Day"
    Calendar ||--o{ fact_budget : "Month"
    dim_cinema ||--o{ fact_tickets : "Cinema ID"
    dim_cinema ||--o{ fact_screenings : "Cinema ID"
    dim_cinema ||--o{ fact_concessions : "Cinema ID"
    dim_cinema ||--o{ fact_budget : "Cinema ID"
    dim_film ||--o{ fact_tickets : "Film Version ID"
    dim_film ||--o{ fact_screenings : "Film Version ID"
    dim_start_hour ||--o{ fact_tickets : "Start Hour"
    dim_start_hour ||--o{ fact_screenings : "Start Hour"
    dim_ticket_type ||--o{ fact_tickets : "Ticket Type ID"
    dim_member ||--o{ fact_tickets : "Member ID"
```

| Table | Role | One row is | Rows | Source |
|---|---|---|---|---|
| `fact_tickets` | Fact | 1 ticket | – | Ticketing system |
| `fact_screenings` | Fact | 1 screening, with its seats | – | Ticketing system |
| `fact_concessions` | Fact | 1 line of a receipt | – | Bar tills |
| `fact_budget` | Fact | 1 month × cinema | – | Finance file |
| `dim_cinema` | Dimension | 1 cinema | 7 | Ticketing system |
| `dim_film` | Dimension | 1 version of a film | – | Ticketing system |
| `dim_start_hour` | Dimension | 1 hour of the day | 24 | Created in Power Query |
| `dim_ticket_type` | Dimension | 1 type of ticket | – | Ticketing system |
| `dim_member` | Dimension | 1 loyalty card | – | Loyalty system |
| `Calendar` | Dimension | 1 day | 1,095 | Created in Power Query |
| `_Measures` | Measures | – | – | – |

"–" in Rows: not counted, because the documentation was generated without a connection to the model.

## Relationships that need explaining

- **Cinema Day, not Purchase Date.** Big releases sell weeks ahead: by purchase date, a Saturday would look empty. Purchase Date is inactive and no measure uses it yet.
- **Two facts share the film and the hour.** That is what makes occupancy by film possible. `fact_concessions` has neither.

## Columns that need explaining

| Column | Meaning |
|---|---|
| `fact_tickets[Cinema Day]`, `fact_screenings[Cinema Day]` | Day of the screening. One that starts before 04:00 belongs to the day before |
| `fact_tickets[Status]` | `Scanned` (came in), `Sold` (did not come) or `Refunded` |
| `Calendar[Film Week]` | Thursday to Wednesday, named after its Thursday |
| `dim_film[Film]`, `dim_film[Version]` | One film, several versions. A hierarchy joins them |
| `dim_cinema[Opened On]`, `dim_cinema[Closed Periods]` | Used by same-cinema growth to leave a cinema out |

## Measures

Two of the measures of the [catalog](../../../context/silver/example/measure-catalog.csv), as an example.

### Audience

#### Occupancy (M05)

- **Means:** how full the rooms were.
- **Do not slice by:** ticket type or member. Seats are offered to everyone.
- **Watch out:** the total is all admissions over all seats, not the average of the rows. Cancelled screenings are out.

```dax
DIVIDE ( [Admissions], [Seats Offered] )
```

### Revenue

#### Spend per Head (M08)

- **Means:** what each person who came in spends at the bar, without VAT.
- **Do not slice by:** film, start hour, ticket type or member. The measure returns blank instead of a wrong number.
- **Watch out:** it is per person, not per receipt.

```dax
VAR _notByTheBar =
    ISCROSSFILTERED ( dim_film )
        || ISCROSSFILTERED ( dim_start_hour )
        || ISCROSSFILTERED ( dim_ticket_type )
        || ISCROSSFILTERED ( dim_member )
RETURN
    IF ( NOT _notByTheBar, DIVIDE ( [Net Concessions], [Admissions] ) )
```

## Security

- **Cinema manager:** sees only the cinemas assigned to them, in every fact. Someone with no cinema assigned sees nothing.

## Data and refresh

- Three sources, all through parameters: `ServerName`, `DatabaseName` and `BudgetFolder`.
- Full refresh every day at 06:00, after the ticketing system closes the cinema day.

## Differences between catalog and model

- **M06 and M09** are Pending in the catalog and are not in the model, as expected.

## What was checked

| Check | Result | Date and environment |
|---|---|---|
| Net Box Office 2025 against the audited accounts | Passed | 2026-12-18, `WORKSPACE_DEV` |
| Every measure evaluates; `Tests.Run` | Passed | 2027-01-08, `WORKSPACE_DEV` |
| Cinema manager role, with an account of each cinema | Not run: waiting for test accounts | – |
