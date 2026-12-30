---
created: 2026-12-15
status: v1
tags:
  - bus-matrix
  - modeling
source:
  - "[[2026-12-14 Reunião diretoria - ata]]"
  - "[[2026-12-14 Reunião diretoria - painel de gestão]]"
---
# Bus matrix: Golden Labs

**Basis:** `AGENTS.md`, minutes from 14/12/2026, and the semantic model `Golden_labs_gabarito.SemanticModel`.
**Measure catalog:** [[catalogo-de-medidas.csv]] (one row per measure, with the same IDs cited below).

## 1. Business processes and grain

| Process | Fact | Grain | Date that determines the time period | Measures |
|---|---|---|---|---|
| **Service** | `f_atendimento` | 1 item (exam or fee) from a service encounter | `f_atendimento[Data Atendimento]` (active relationship) | M01, M02, M03, M05, M14, M20 to M22, M24 to M33 |
| **Receipt** | `f_atendimento` + `d_convenio[Prazo de Pagamento (dias)]` | 1 item | Service date + payer payment term (calculated in the measure) | M04, M23 |
| **Report** | `f_atendimento` | 1 item with a report (excluding fees and canceled items) | `f_atendimento[Data Liberação]` (inactive relationship, `USERELATIONSHIP`). Pending: Service Date | M10, M11, M12, M19 |
| **Target** | `f_meta` | 1 month × unit | `f_meta[Mês]` (first day of the month) | M08, M09, M15 to M18 |
| **Patient registration** | `d_paciente` | 1 patient | `d_paciente[Data de Cadastro]` (no relationship; filtered in the measure) | M06, M07 |

No new processes beyond these five appeared in the minutes.

## 2. The matrix

| Process | Grain | Calendar | Unit | Patient | Payer | Procedure | Receptionist |
|---|---|---|---|---|---|---|---|
| Service | Item | X | X | X ¹ | X | X | X ² |
| Receipt | Item | X ³ | X | X ¹ | X | X | X ² |
| Report | Item with report | X ⁴ | X | X ¹ | X | X | X ² |
| Target | Month × unit | X (month/year) ⁵ | X | — ⁶ | — ⁶ | — ⁶ | — ⁶ |
| Patient registration | Patient | X ⁷ | — ⁸ | X ¹ | — ⁸ | — ⁸ | — ⁸ |

**Conformed dimensions:** Calendar and Unit. These are the only dimensions that connect Service and Target, and they enable actuals to be compared with targets. Any visual showing % of target may use only Calendar (month or year) and Unit on its axes.

**Attribute in the fact:** `f_atendimento[Faixa Etária]` (C02) depends on the service date, so it belongs in the fact, not in `d_paciente`.

## 3. Notes and exceptions

1. **Patient, GDPR.** Slice only by aggregated attributes (City → Neighborhood, Age Group, Gender). Never by `ID Paciente`. Every patient measure returns blank when the group has fewer than 10 patients. Location always uses the `City > Neighborhood` hierarchy ("Centro" exists in 3 cities).
2. **Receptionist.** Can slice service encounters (team analysis), but `d_recepcionista[ID Unidade]` is the receptionist's **assigned unit** and does not determine the service unit. The unit always comes from `f_atendimento[ID Unidade]` (floaters are assigned to the Central unit).
3. **Receipt.** The date is calculated in the measure (Service Date + payer payment term); there is no physical relationship. This is a contractual forecast, not an actual payment. Two limits:
   - The `Calendar` runs through 31/12/2027 and covers the conservative limit of 09/04/2027 (10/12/2026 + the maximum term of 120 days). The receipt measure still needs to calculate and apply the expected date; extending the calendar does not create the measure.
   - The dataset starts on 02/01/2025. Receipts from Jan through Apr 2025 may be **incomplete**, because services from 2024 that would have been paid in those months are not in the data. `Calendar[Recebimento Potencialmente Incompleto]` flags this period based on the maximum term of 120 days; the column does not restore history or create automatic alerts. Future visuals and measures should also indicate this limitation in totals that include these dates.
4. **Report.** Released reports and reports on time use the release date (inactive relationship). Pending items (blank release date) do not have that date and are positioned by service date. Fees (`d_procedimento[Setor] = "Atendimento"`) and canceled items (`Qtde Item = 0`) do not have reports. Business day = `Calendário[Dia Útil]` (Monday to Friday, excluding `feriados_rj`; Saturday does not count).
5. **Target × Calendar.** `f_meta[Mês]` links to the first day of the month. Targets can be read only by **month or year, never by day**. In the open month, the target is prorated by business days elapsed through the last date with data (10/12/2026).
6. **Target × Patient, Payer, Procedure, Receptionist.** A target exists only by month × unit. These filters cannot be answered: target percentages (M17, M18) return blank when any of them are filtered.
7. **Registration × Calendar.** `d_paciente[Data de Cadastro]` has no relationship with `Calendário`. The period is read in the measure (`MIN` and `MAX` of `Calendário`). Patients registered since 2010 (migration) fall outside the calendar but are included in the cumulative base.
8. **Registration × Unit, Payer, Procedure, Receptionist.** A patient has no unit or payer in the registration record; those come from service encounters. Therefore, **Registered Patients (M06) does not respond** to the dashboard's unit and payer filters. New Patients (M07) does, because it requires a service encounter in the period (combines Registration with Service).
9. **Payer.** `d_convenio[Status]` is used only for the list of current contracts. No measure filters on `Status = "Ativo"` (Sol Nascente was billed through Jun 2025).
10. **Same-unit growth.** A unit is included only if `d_unidade[Data de Inauguração]` is earlier than the start of the comparison period (both complete periods). Recreio (02/03/2026) appears as a "New unit," with revenue but no percentage.

## 4. Traceability

### Page → measures

| Page | Measures |
|---|---|
| Overview | M03 Billed Revenue, M01 Service Encounters, M14 Average Ticket, M05 Patients Served, M07 New Patients, M17/M18 % of Target. Comparisons: T01 to T04 (previous month and year, through the same day) |
| Finance | M03 vs. M04 (Billed vs. Received), M20 Fees, M21 % Fees, M22 % SUS, M23 Receivables. Payer and term: `d_convenio[Convênio]`, `d_convenio[Prazo de Pagamento (dias)]` |
| Units and Targets | M03, M01, M08, M09, M15 to M18, M24 to M33 (same units, billed revenue alongside volume), M33 Unit Status |
| Patients | M06 Registered, M05 Served, M07 New, C02 Age Group, `City > Neighborhood` hierarchy |
| Reports | M19 % Reports on Time, M10, M11, M12 Pending. Slicers: `d_procedimento[Setor]`, `d_procedimento[Realização]` (In-house vs. Partner) |

### Measure → page

Every measure has a page, with three exceptions that exist only to support other measures:

- **M02 Exams Performed:** enters the dashboard through same-unit exam growth (M30 to M32). If leadership wants the standalone number, it fits on Overview or Units and Targets.
- **M13 Last Refresh Date:** helper (open month and prorated target). It can appear in the footer of every page ("data through 10/12/2026").
- **C01 Age at Service:** hidden; it only feeds C02.

### Definition → measure

| Approved definition | Measures |
|---|---|
| Service encounter | M01 |
| Exams Performed | M02 |
| Billed Revenue | M03 |
| Received Revenue | M04, M23 |
| Value | M03, M04 (always `f_atendimento[Valor]`, never the list price) |
| Average Ticket | M14 |
| Growth (same units) | M24 to M33 |
| Open month | T01 to T04, M13, M15, M16 |
| Target | M08, M09, M15 to M18 |
| Unit | All: unit always comes from `f_atendimento[ID Unidade]` |
| Patients (3 concepts) | M05, M06, M07 |
| New Patient | M07 |
| Age Group | C01, C02 |
| Location | `d_paciente[Cidade > Bairro]` hierarchy (no dedicated measure) |
| Report on Time | C03, C04, M10, M11, M12, M19 |
| Payer status | Negative rule: no measure filters by status |
