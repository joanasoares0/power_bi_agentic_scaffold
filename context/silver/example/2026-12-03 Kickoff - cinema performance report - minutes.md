---
created: 2026-12-04
status: approved
tags:
  - minutes
  - example
source:
  - "[[2026-12-03 Kickoff - cinema performance report]]"
---
> **Example.** What `transcript-to-minutes` should produce from the [example transcript](<../../bronze/example/2026-12-03 Kickoff - cinema performance report.md>). Farol Cinemas is an invented company. Delete it when you start your project.

# Minutes: cinema performance report

**Meeting:** 2026-12-03, 15:00 to 15:11 · video call
**Present:** Teresa Vidal (managing director) · Duarte Pinho (finance director) · Marta Leal (head of operations) · Inês Caldeira (BI developer)
**Why we met:** last year had two totals, 1.1 million and 1.24 million "admissions", and both had already been used outside the company.

## 1. What each term means

| Term | Rule | Without it | Said at |
|---|---|---|---|
| **Admissions** | Tickets scanned at the door | No-shows would count as people | 00:00:38, 00:00:47 |
| **Tickets Sold** | Every ticket sold, except refunded ones | Hides that no-shows are growing | 00:00:58, 00:01:04 |
| **Net Box Office** | Price paid for the ticket, without VAT and without the booking fee | Marketing's number, with VAT, is always higher | 00:01:29, 00:01:47 |
| **"Box office"** alone | Not used. The name always says Net | Two readings of the same page | 00:01:32 |
| **Cinema day** | The day of the screening, not of the purchase. A screening that starts before 04:00 belongs to the day before | Late shows move Friday's results to Saturday | 00:02:08, 00:02:15, 00:02:31 |
| **Film week** | Thursday to Wednesday | New films open on Thursday | 00:02:39 |
| **Open week** | Compared up to the same weekday, with the previous week and with the same week of last year | Four days against seven look like a disaster | 00:02:53, 00:03:07 |
| **Occupancy** | All admissions ÷ all seats on sale. Cancelled screenings do not count | An average of screenings gives a small morning show too much weight | 00:03:18, 00:03:37, 00:03:43 |
| **Spend per Head** | Concessions without VAT ÷ admissions | One receipt can be a whole family | 00:04:03, 00:04:11 |
| **Same-cinema growth** | By month: only cinemas open for the whole month in both years. The total is shown next to it | Aveiro (opened 2026-04-17) inflates growth. Évora was closed in February and March | 00:04:43, 00:04:56, 00:05:02 |
| **Budget** | By cinema and month, for admissions and net box office | It does not exist by film or by day | 00:05:13, 00:05:19 |
| **Film** | One line per film. Its versions (dubbed, 3D...) one level below | One film shows up as four | 00:06:03 |
| **Member privacy** | Groups of 20 people or more, and nobody by name. It also applies to queries made by AI | Personal data | 00:06:15 |

## 2. Other decisions

| Page | For | Question it answers | Said at |
|---|---|---|---|
| **Week** | Managing director | Are we doing well this week? Admissions, net box office, occupancy and spend per head, on one screen | 00:06:56 |
| **Cinemas** | Finance director | How did each cinema do this month, against the budget and last year? | 00:07:06 |
| **Programme** | Head of operations | Which films and which hours fill the rooms? | 00:07:14 |

- **Filters on every page:** cinema and dates. 00:07:29
- **Cinema managers** see only their own cinema. 00:07:35
- **Budget during the month:** until there is a method, only closed months are compared. 00:05:49

## 3. Not in this version

- **Spend per head by film:** the till at the bar does not know the film. 00:04:17
- **Forecast by film** (Teresa Vidal): next year. It needs two years of clean data by film. 00:08:00, 00:08:08
- **Distributor settlements:** they stay in the finance system. 00:08:10

## 4. How we know it is right, and what comes next

- [ ] **The model is right when** Net Box Office for 2025 = **€6,318,402.17** (audited figure). 00:08:22
- Admissions of "about 1.1 million" is an order of magnitude, not a check. 00:08:39
- [x] Send the minutes · Inês Caldeira · 2026-12-04. 00:08:53
- [ ] Send the list of cinema managers · Marta Leal · 2026-12-04. 00:07:51
- [ ] Finish the model · Inês Caldeira · 2026-12-18. 00:08:53
- [ ] Check the 2025 figure · Duarte Pinho · 2026-12-18. 00:09:02
- [ ] Finish the pages · Inês Caldeira · 2027-01-08. 00:08:53
- Meeting with the bank: 2027-01-21. 00:08:49

## 5. Still open

- **Active member:** a visit in the last 6 or 12 months? · Inês Caldeira asks marketing. 00:06:45
- **Budget in the middle of the month:** an equal share per day was rejected, because a Saturday is worth much more than a Tuesday. · Inês Caldeira brings a proposal. 00:05:38, 00:05:43

## 6. Changes to earlier rules

None: these are the first minutes of the project.
