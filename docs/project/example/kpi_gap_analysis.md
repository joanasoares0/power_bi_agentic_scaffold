> **Example.** See the [note in the index](README.md). Generated on 2027-01-08, from commit `4e1f0ac`.

# KPI gap analysis

The report says well how much Farol Cinemas sells, and how full the rooms are. **It has no quality KPI:** no-shows, refunds and cancelled screenings are in the data, but on no page. Start with the No-show Rate, which came up in the kickoff, and with Net Box Office per Seat.

**The KPIs in sections 3 and 4 are proposals.** Nobody approved them. An accepted one goes to `bus-matrix`, as `Pending`, before any DAX.

## 1. The KPIs we have

Sources: the [measure catalog](../../../context/silver/example/measure-catalog.csv) and the [report](cinema-performance.report.md).

| ID | KPI | Category | Why this category | Page | Status |
|---|---|---|---|---|---|
| M01 | Admissions | Strategic | | Week, Cinemas, Programme | Approved |
| M02 | Tickets Sold | Strategic | | Programme | Approved |
| M03 | Net Box Office | Strategic | | Week, Cinemas | Approved |
| M04 | Seats Offered | Capacity | | Programme | Approved |
| M05 | Occupancy | Capacity | Says how much of the capacity is used, not what each seat earns | Week, Programme | Approved |
| M06 | Average Ticket Price | Productivity | What each ticket brings in | Cinemas | Pending |
| M07 | Net Concessions | Strategic | | Cinemas | Approved |
| M08 | Spend per Head | Productivity | What each visitor brings in at the bar | Week | Approved |
| M09 | Active Members | Strategic | | None yet | Pending |
| – | % of budget | Strategic | | Cinemas | Not in the catalog |
| – | Same-cinema growth | Strategic | | Cinemas | Not in the catalog |
| – | Total growth | Strategic | | Cinemas | Not in the catalog |

The last three are on a page and have no row in the example catalog. In a real project, add them before anything new.

## 2. Where the gaps are

| Category | KPIs | Pages | What nobody can answer today |
|---|---|---|---|
| Productivity | 2, one Pending | Week, Cinemas | Which films and hours earn the most from the seats they take? |
| **Quality** | **0** | **None** | How many people pay and do not come? How often do we refund or cancel? |
| Capacity | 2 | Week, Programme | How many screenings does the programme have? |
| Strategic | 8, one Pending | Week, Cinemas, Programme | How much of the audience is loyal? How much is sold in advance? |

## 3. Proposed KPIs, with the data we have

| # | KPI | Category | Calculation | Uses | Slice by | Page | Priority |
|---|---|---|---|---|---|---|---|
| P1 | No-show Rate | Quality | (Tickets Sold − Admissions) ÷ Tickets Sold | M01, M02 | Calendar, Cinema, Film, Start hour, Ticket type | Programme | High |
| P2 | Net Box Office per Seat | Productivity | Net Box Office ÷ Seats Offered | M03, M04 | Calendar, Cinema, Film, Start hour | Programme | High |
| P3 | Screenings Held | Capacity | Count of screenings that were not cancelled | `fact_screenings[Status]` | Calendar, Cinema, Film, Start hour | Programme | Medium |
| P4 | Cancellation Rate | Quality | Cancelled screenings ÷ all screenings | `fact_screenings[Status]` | Calendar, Cinema, Film, Start hour | Programme | Medium |
| P5 | Refund Rate | Quality | Refunded tickets ÷ all tickets, refunded ones included | `fact_tickets[Status]` | Calendar, Cinema, Film, Start hour, Ticket type | Cinemas | Medium |
| P6 | Advance Sales Share | Strategic | Tickets Sold bought before the cinema day ÷ Tickets Sold | M02, `fact_tickets[Purchase Date]`, `[Cinema Day]` | Calendar, Cinema, Film, Start hour, Ticket type | Programme | Low |
| P7 | Member Share of Admissions | Strategic | Admissions with a loyalty card ÷ Admissions | M01, `fact_tickets[Member ID]` | Calendar, Cinema, Film, Start hour | Cinemas | Low |

**Priority:** High answers a question the readers already asked. Medium explains a KPI that is already on a page. Low is useful, but nobody asked for it.

All seven are ratios of totals, except P3. Their total is never the average of the rows.

### P1. No-show Rate

- **Decision it helps with:** operations can send reminders, or review the refund rules, where more people do not come. The minutes already say that no-shows are growing (00:00:58).
- **Watch out:** a ticket for a future day is sold and not yet scanned. Count only cinema days that are over, or every advance sale looks like a no-show.
- **To confirm:** do all cinemas scan every ticket? Marta Leal.

### P2. Net Box Office per Seat

- **Decision it helps with:** choosing between two films for the same hour. A full room with cheap tickets can earn less than a half-full one.
- **Watch out:** not by ticket type or member, for the same reason as Occupancy: seats are offered to everyone.
- **To confirm:** does Marta Leal want it next to Occupancy, or in place of it, in the heat map?

### P3. Screenings Held

- **Decision it helps with:** seeing whether more admissions come from fuller rooms or from more screenings.
- **Watch out:** it must leave out the same screenings as Seats Offered.
- **To confirm:** nothing.

### P4. Cancellation Rate

- **Decision it helps with:** finding the cinemas and hours where the programme fails.
- **Watch out:** Occupancy leaves cancelled screenings out, so it can go up when more are cancelled. Show the two together.
- **To confirm:** does the system keep every cancelled screening, or are some deleted? Marta Leal.

### P5. Refund Rate

- **Decision it helps with:** finance sees sales that were lost after being made.
- **Watch out:** a cancelled screening can cause many refunds. Read it next to P4. The day is that of the screening, not of the refund.
- **To confirm:** by number of tickets or by value? Duarte Pinho.

### P6. Advance Sales Share

- **Decision it helps with:** opening more screenings for a film that sells early.
- **Watch out:** it compares two dates of the same ticket, so it does not need the inactive relationship. Recent and future days are not complete.
- **To confirm:** does "in advance" mean the day before, or a week before? Marta Leal.

### P7. Member Share of Admissions

- **Decision it helps with:** knowing if the loyalty card brings people in, without waiting for the definition of Active Members (M09).
- **Watch out:** only groups of 20 people or more. It counts visits, not people.
- **To confirm:** is `Member ID` blank when there is no card? Inês Caldeira checks in the data.

## 4. Useful, but the data is missing

| KPI | Category | What is missing | Who could have it |
|---|---|---|---|
| Admissions per staff hour | Productivity | Hours worked, by cinema and day | To find out |
| Share of sold-out screenings | Capacity | A documented key that links each ticket to its screening | Ticketing system |
| Customer satisfaction | Quality | Survey or review results | Marketing, to confirm |

## 5. Considered and left out

- **Empty seats:** the same information as Occupancy, in another form.
- **Admissions per screening:** mixes the size of the room with the demand. Occupancy and P3 answer better.
- **Spend per Head by film:** the till at the bar does not know the film.
- **Margin by film:** needs the distributor settlements, which are out of scope.

## 6. Next steps

- [ ] Accept or refuse P1 and P2 · Marta Leal
- [ ] Decide if quality needs its own page, or a place in Programme · Teresa Vidal, Marta Leal
- [ ] Add the accepted ones to the catalog, as `Pending`, with `bus-matrix` · Inês Caldeira
