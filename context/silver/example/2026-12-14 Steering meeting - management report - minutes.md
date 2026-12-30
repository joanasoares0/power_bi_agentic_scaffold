---
created: 2026-12-14
status: approved
tags:
  - minutes
  - example
source:
  - "[[2026-12-14 Steering meeting - management report]]"
---
> **Example.** What `transcript-to-minutes` should produce from the [example transcript](<../../bronze/example/2026-12-14 Steering meeting - management report.md>). Based on the minutes by Ana Leticia Sampaio (see [ATTRIBUTIONS.md](../../../ATTRIBUTIONS.md)), with the source of each rule added. Delete it when you start your project.

# Minutes: management report alignment

**Date:** 2026-12-14, 10:00 to 10:16 · Microsoft Teams
**Participants:** Henrique Vasconcelos (CEO) · Patrícia Lemos (CFO) · Mariana Rocha (BI)
**Goal:** agree on what each number means **before** building the report.

> **The problem, in one sentence:** in the same board meeting, "visits in the year" had three numbers: 60 thousand (CEO), 250 thousand (CFO) and a third one from Sales.

---

## 1. Approved definitions

| Term | Definition | Why it matters | Source |
|---|---|---|---|
| **Visit** | One time the patient came in = one distinct visit ID | Counting rows gives items, not visits (60 thousand vs 250 thousand) | 00:01:10, 00:01:31 |
| **Tests Performed** | Sum of the quantity, **without the fees**. Quantity 0 = cancelled | Home collection and urgency fees are not tests | 00:01:52 |
| **Invoiced Revenue** | Amount charged, by **visit date**. Fees are included | The CEO's number | 00:02:12, 00:02:56, 00:03:15 |
| **Received Revenue** | Amount charged, by visit date **+ the health plan's payment term** | The CFO's number. A forecast from the contract, not actual settlement. SUS pays in 120 days | 00:02:56, 00:03:15 |
| **"Revenue" on its own** | **Ask which one.** In the report, always with its qualifier | The CEO wanted "invoiced by default". The CFO's position won | 00:03:36, 00:03:48 |
| **Amount** | Always the amount on the visit, never catalog price × quantity | The private price list inflates revenue by some 40% | 00:04:08 |
| **Average Ticket** | Invoiced Revenue ÷ visits | Per visit, not per test | 00:04:42, 00:04:47 |
| **Same-location growth** | Only locations with both periods complete. Shown next to total growth, and next to visits and tests | Separates the new location (Recreio) and the 6% price increase from real growth | 00:05:17, 00:05:34, 00:05:56 |
| **Open month** | Compared **up to the same day** of the previous month and of the previous year | December "dropped 65%" because ten days were compared with a full month | 00:06:27, 00:06:42 |
| **Target** | Month × location. Visits target = visits; revenue target = invoiced | It cannot be sliced by day, health plan or test | 00:07:00, 00:07:06, 00:07:17 |
| **Target in the open month** | Proportional to the **business days** elapsed. Closed months use the full target | Ten days against a full-month target look like failure | 00:07:48, 00:08:02 |
| **Location** | Where the visit happened, not the receptionist's assignment | Floating staff would inflate Centro | 00:08:23 |
| **Patients** | Three numbers: registered, seen, new | "How many patients?" has three right answers | 00:08:47, 00:09:01 |
| **New Patient** | Registration date in the period **and** at least one visit in the same period | "First visit" creates a false peak in January 2025 | 00:09:31, 00:09:41 |
| **Age Band** | Age **on the visit date**: 0-17, 18-39, 40-59, 60+ | Today's age inflates the 60+ of the past | 00:09:54, 00:09:58 |
| **Patient location** | Always city → district | "Centro" exists in three cities | 00:10:15 |
| **Result on time** | Business days from visit to release ≤ the test's deadline. Pending results stay out, and are shown separately. Fees and cancelled tests have no result | Pending is not late | 00:11:06, 00:11:43, 00:11:52 |
| **Business day** | Monday to Friday, except national, state, municipal and optional holidays. Saturday does not count | The lab opens on Saturday, but only for collection | 00:11:17 |
| **Health plan status** | For the list of contracts in force, never to filter history | Sol Nascente would disappear from 2025 | 00:12:22, 00:12:30 |
| **Privacy (LGPD)** | Only aggregated data, at least 10 patients per group, **including the AI's queries** | Non-negotiable for the CFO | 00:10:24, 00:10:35 |

## 2. Decisions

| Page | Who it is for | What it shows | Source |
|---|---|---|---|
| **Overview** | CEO | Invoiced Revenue, Visits, Average Ticket, Patients Seen, New Patients, % of target; vs previous month and year; monthly trend | 00:12:40 |
| **Finance** | CFO (executives only) | Invoiced vs Received, by health plan and term, SUS share, fees, received in the coming months | 00:13:02, 00:13:13, 00:14:04 |
| **Locations and Targets** | Executives and managers | Actual vs target by location, same-location growth, Recreio as a new location | 00:13:23 |
| **Patients** | Executives and managers | Registered, seen, new, age band, city → district | 00:13:33 |
| **Results** | Executives and managers | % on time by department, internal vs partner, pending | 00:13:42 |

- **Filters on every page:** period, location and health plan. The target does not respond to health plan. Source: 00:13:51
- **Results** are always split between internal and partner lab. Source: 00:11:56
- **Audience of the first version:** executives. Source: 00:14:06

## 3. Out of scope

- **WhatsApp bot** (CEO): phase 2. It needs the definitions above written in the model. Source: 00:14:29
- **Access for location managers:** to be defined in the second delivery. Source: 00:14:06
- **Rejected claims and insurer delays** (CFO): left for another conversation. Source: 00:03:15

## 4. Acceptance criterion and next steps

- [ ] **Acceptance:** Invoiced Revenue for 2025 = **R$ 4,237,874.85** (accounting close). Source: 00:15:10
- [ ] Check the % of results on time by hand, on a sample · Mariana · before showing it. Source: 00:15:21
- [ ] Send the summary of definitions · Mariana · 2026-12-14. Source: 00:14:57
- [ ] First version of the model and pages · Mariana · 2026-12-16. Source: 00:14:57
- [ ] Adjustments · before Christmas. Validation with the December close · January. Source: 00:14:57
- [ ] Board meeting · 2027-01-12. Source: 00:14:51

## 5. Open questions

- **Registered patients:** the whole base up to the date, or only those registered in the period? · CEO
- **Managers' access:** the CEO said everyone sees every location "for now" (00:13:57). Does that hold for the second delivery? · CEO

## 6. What changes from what already existed

First minutes of the project.
