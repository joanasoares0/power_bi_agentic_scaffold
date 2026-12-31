> **Example.** What `bus-matrix` should produce from the [example minutes](<2026-12-03 Kickoff - cinema performance report - minutes.md>). Farol Cinemas is an invented company. Delete it when you start your project.

# Bus matrix: Farol Cinemas

## 1. Business processes and grain

| Process | Table | One row is | Date used |
|---|---|---|---|
| **Ticketing** | `fact_tickets` | 1 ticket | Cinema Day (active). Purchase Date is inactive |
| **Screening** | `fact_screenings` | 1 screening, with its seats | Cinema Day (active) |
| **Concessions** | `fact_concessions` | 1 line of a receipt | Cinema Day (active) |
| **Budget** | `fact_budget` | 1 month × cinema | First day of the month |

## 2. The matrix

| Process | Grain | Calendar | Cinema | Film | Start hour | Ticket type | Member |
|---|---|---|---|---|---|---|---|
| Ticketing | Ticket | X | X | X | X | X | X ¹ |
| Screening | Screening | X | X | X | X | — ² | — ² |
| Concessions | Receipt line | X | X | — ³ | — ³ | — ³ | — ³ |
| Budget | Month × cinema | X (month) ⁴ | X | — ⁴ | — ⁴ | — ⁴ | — ⁴ |

Calendar and Cinema are shared by the four processes. A ratio that joins two of them (occupancy, spend per head, % of budget) is only safe by the dimensions that **both** have.

## 3. Notes and exceptions

1. **Member.** Groups of 20 or more, never one person.
2. **Screening × ticket type and member.** Seats are offered to everyone. Occupancy by ticket type would divide some of the tickets by all of the seats.
3. **Concessions.** The till does not know the film, the hour of the screening or the ticket.
4. **Budget.** Planned by month and cinema only. Not compared while the month is open, until the method is agreed.

## 4. Traceability

Only for the measures of the [example catalog](measure-catalog.csv).

| Page | Measures |
|---|---|
| Week | M01, M03, M05, M08 |
| Cinemas | M01, M03, M06, M07 |
| Programme | M01, M02, M04, M05 |
| None yet | M09, until its definition is agreed |

| Definition in the minutes | Measures |
|---|---|
| Admissions | M01 |
| Tickets Sold | M02 |
| Net Box Office | M03, M06 |
| Occupancy | M04, M05 |
| Spend per Head | M07, M08 |
| Active member (open) | M09 |
