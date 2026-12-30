> **Example.** What `bus-matrix` should produce from the [example minutes](<2026-12-14 Steering meeting - management report - minutes.md>). Adapted from the bus matrix by Ana Leticia Sampaio (see [ATTRIBUTIONS.md](../../../ATTRIBUTIONS.md)). Delete it when you start your project.

# Bus matrix: Golden Labs

## 1. Business processes and grain

| Process | Fact | Grain | Date |
|---|---|---|---|
| **Visit** | `fact_visits` | 1 item (test or fee) of a visit | Visit Date (active) |
| **Cash receipt** | `fact_visits` + `dim_health_plan[Payment Term (days)]` | 1 item | Visit Date + term (calculated in the measure) |
| **Result** | `fact_visits` | 1 item with a result (no fees, no cancelled items) | Release Date (inactive, `USERELATIONSHIP`). Pending: Visit Date |
| **Target** | `fact_target` | 1 month × location | Month (day 1) |
| **Patient registration** | `dim_patient` | 1 patient | Registration Date (no relationship, filtered in the measure) |

## 2. The matrix

| Process | Grain | Calendar | Location | Patient | Health plan | Test | Receptionist |
|---|---|---|---|---|---|---|---|
| Visit | Item | X | X | X ¹ | X | X | X ² |
| Cash receipt | Item | X ³ | X | X ¹ | X | X | X ² |
| Result | Item with a result | X ⁴ | X | X ¹ | X | X | X ² |
| Target | Month × location | X (month/year) ⁵ | X | — ⁵ | — ⁵ | — ⁵ | — ⁵ |
| Patient registration | Patient | X ⁶ | — ⁷ | X ¹ | — ⁷ | — ⁷ | — ⁷ |

**Conformed dimensions:** Calendar and Location. They are the only ones that connect Visit and Target, so a % of target can only be read by them.

## 3. Notes and exceptions

1. **Patient, privacy.** Sliced only by aggregated attributes (City → District, Age Band). Never by `Patient ID`. Blank below 10 patients.
2. **Receptionist.** For looking at the team. Their location is an assignment: the location is always `fact_visits[Location ID]`.
3. **Cash receipt.** A forecast from the contract, not actual settlement. The first months may be incomplete, because visits from before the first loaded date are missing.
4. **Result.** Released and on time use the release date. Pending results have no release date, so they stay on the visit date.
5. **Target.** It exists only by month × location. Never by day, and it does not respond to the other filters.
6. **Registration × Calendar.** There is no relationship: the measure reads the period.
7. **Registration × other dimensions.** The patient record has no location or health plan: they come from the visit.

## 4. Traceability

Only the measures in the [catalog extract](measure-catalog.csv).

| Page | Measures |
|---|---|
| Overview | M01 Visits, M03 Invoiced Revenue, M06 Average Ticket |
| Finance | M03 Invoiced Revenue, M04 Received Revenue |
| Locations and Targets | M01 Visits, M02 Tests Performed (volume next to revenue), M03 Invoiced Revenue |
| Patients | M05 Registered Patients |

| Definition | Measures |
|---|---|
| Visit | M01 |
| Tests Performed | M02 |
| Invoiced Revenue, Amount | M03 |
| Received Revenue | M04 |
| Patients (registered) | M05 |
| Average Ticket | M06 |
