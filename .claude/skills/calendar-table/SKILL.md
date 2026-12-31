---
name: calendar-table
description: Adds the project's standard Calendar table to a Power BI model, written in Power Query (M) and TMDL, with month and quarter columns, local holidays, business days and a running business day number, and marks it as the date table. Use for a calendar, date table or time dimension, for holidays and business days, to replace auto date/time or a DAX calendar, or when time intelligence gives wrong results.
---

# Calendar table

One calendar for the whole model, always built the same way. Copy the code below and change the parameters: do not write another from memory.

> `fact_sales`, `fact_target`, `Order Date` and `Delivery Date` are **examples**. Use the project's names.

## 1. Decide before writing code

| Question | Why it matters |
|---|---|
| Is there already a date table at the source, shared by other models? | Use that one, if it has no gaps and covers the period. Two calendars will disagree one day |
| **Which years?** | Complete years only: time intelligence fails on partial ones. From the first date in any fact to the last date anyone needs, **including future ones** (targets, due dates, order date + the longest payment term) |
| **What is a business day here?** | Usually Monday to Friday without holidays. Open on Saturdays does not mean that Saturday counts. Ask about optional holidays too |
| Does the fiscal year start in another month? Are there special weeks (4-4-5, Thursday to Wednesday)? | They are business definitions. Ask, and add columns for them |
| Are the timestamps in UTC? | Convert to the time zone of the business **before** taking the date. Otherwise, late sales move to the next day |
| Is the storage mode Direct Lake? | It has no Power Query. Build the same columns upstream |

Record the answers in `AGENTS.md`.

## 2. Prepare the model

- **No MCP? Close Desktop first.** It overwrites the files when it saves.
- **Old calendar in DAX, or `LocalDateTable_*` tables?** Show them and propose the replacement. `data-modeling` explains how to turn off auto date/time.
- **The facts need columns with the date only.** If they only have date and time, create them first (`data-modeling`, "Power Query").

## 3. Load the holidays without showing them

The calendar needs the holidays, and nobody else does. So they are a query, not a table of the model.

In `definition/expressions.tmdl`:

```tmdl
/// Local holidays. Only the Calendar uses this query
expression holidays =
		let
		    File = Csv.Document(File.Contents(DataFolder & "\holidays.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
		    Named = Table.PromoteHeaders(File),
		    Typed = Table.TransformColumnTypes(Named, {{"Date", type date}, {"Holiday", type text}}, "en-US")
		in
		    Typed

	annotation PBI_ResultType = Table
```

- `DataFolder` is a parameter with the folder. If the project has another way to reach its files, use that.
- The file needs the columns `Date` and `Holiday`, and **every year of the calendar**. A year with no holidays gives no error, only wrong business days.
- `"en-US"` tells how the dates are written in the file. `2026-12-25` works with any culture.
- If `holidays` is a table today, delete its file in `tables/`, its `ref table` line in `model.tmdl` and its relationships.

## 4. Create the table

In `definition/tables/Calendar.tmdl`, plus the line `ref table Calendar` in `model.tmdl`. If the model already has a Calendar, change that one and keep its `lineageTag` values: reports are connected to them.

```tmdl
/// One row per day. The date table of the model
table Calendar
	dataCategory: Time

	/// The day
	column Date
		dataType: dateTime
		isKey
		formatString: yyyy-mm-dd
		summarizeBy: none
		sourceColumn: Date

		annotation UnderlyingDateTimeDataType = Date

	column Year
		dataType: int64
		formatString: 0
		summarizeBy: none
		sourceColumn: Year

	column Quarter
		dataType: string
		summarizeBy: none
		sourceColumn: Quarter

	column Month
		dataType: string
		summarizeBy: none
		sourceColumn: Month
		sortByColumn: 'Month Number'

	column 'Month Short'
		dataType: string
		summarizeBy: none
		sourceColumn: Month Short
		sortByColumn: 'Month Number'

	column 'Year Month'
		dataType: string
		summarizeBy: none
		sourceColumn: Year Month
		sortByColumn: 'Year Month Number'

	column 'Start of Month'
		dataType: dateTime
		formatString: yyyy-mm-dd
		summarizeBy: none
		sourceColumn: Start of Month

		annotation UnderlyingDateTimeDataType = Date

	column Day
		dataType: int64
		formatString: 0
		summarizeBy: none
		sourceColumn: Day

	column Weekday
		dataType: string
		summarizeBy: none
		sourceColumn: Weekday
		sortByColumn: 'Weekday Number'

	/// Name of the holiday, or blank
	column Holiday
		dataType: string
		summarizeBy: none
		sourceColumn: Holiday

	/// Monday to Friday, except holidays
	column 'Is Business Day'
		dataType: boolean
		formatString: """Yes"";""Yes"";""No"""
		summarizeBy: none
		sourceColumn: Is Business Day

	/// Business days since the first day of the calendar. The difference between two dates is the number of business days between them
	column 'Business Day Index'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Business Day Index

	column 'Month Number'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Month Number

	column 'Year Month Number'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Year Month Number

	column 'Weekday Number'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Weekday Number

	hierarchy 'Year to Day'

		level Year
			column: Year

		level Quarter
			column: Quarter

		level Month
			column: Month

		level Day
			column: Day

	partition Calendar = m
		mode: import
		source =
				let
				    // Change these
				    FirstDay = #date(2025, 1, 1),
				    LastDay = #date(2027, 12, 31),
				    Language = "en-US",
				    WeekendFrom = 6, // 1 = Monday. 6 = the weekend is Saturday and Sunday

				    // Holidays as a record, to find each day by its key instead of joining tables
				    Key = (day as date) as text => Date.ToText(day, [Format = "yyyyMMdd", Culture = "en-US"]),
				    HolidayRows = Table.Distinct(Table.SelectRows(holidays, each [Date] <> null), {"Date"}),
				    HolidayNames = Record.FromList(HolidayRows[Holiday], List.Transform(HolidayRows[Date], Key)),

				    // Some languages write months and weekdays in lowercase
				    Named = (day as date, format as text) as text =>
				        let
				            label = Text.Remove(Date.ToText(day, [Format = format, Culture = Language]), ".")
				        in
				            Text.ReplaceRange(label, 0, 1, Text.Upper(Text.At(label, 0))),

				    // One day, given the business days counted so far
				    Describe = (day as date, counted as number) as record =>
				        let
				            weekday = Date.DayOfWeek(day, Day.Monday) + 1,
				            holiday = Record.FieldOrDefault(HolidayNames, Key(day), null),
				            works = weekday < WeekendFrom and holiday = null
				        in
				            [
				                Date = day,
				                Year = Date.Year(day),
				                Quarter = "Q" & Text.From(Date.QuarterOfYear(day)),
				                Month Number = Date.Month(day),
				                Month = Named(day, "MMMM"),
				                Month Short = Named(day, "MMM"),
				                Year Month Number = Date.Year(day) * 100 + Date.Month(day),
				                Year Month = Named(day, "MMM") & " " & Text.From(Date.Year(day)),
				                Start of Month = Date.StartOfMonth(day),
				                Day = Date.Day(day),
				                Weekday Number = weekday,
				                Weekday = Named(day, "dddd"),
				                Holiday = holiday,
				                Is Business Day = works,
				                Business Day Index = counted + (if works then 1 else 0)
				            ],

				    // Each day continues the count of the day before
				    Days = List.Generate(
				        () => Describe(FirstDay, 0),
				        each [Date] <= LastDay,
				        each Describe(Date.AddDays([Date], 1), [Business Day Index])
				    ),
				    Calendar = Table.FromRecords(
				        Days,
				        type table [
				            Date = date, Year = Int64.Type, Quarter = text, Month Number = Int64.Type, Month = text,
				            Month Short = text, Year Month Number = Int64.Type, Year Month = text, Start of Month = date,
				            Day = Int64.Type, Weekday Number = Int64.Type, Weekday = text, Holiday = nullable text,
				            Is Business Day = logical, Business Day Index = Int64.Type
				        ]
				    )
				in
				    Calendar

	annotation PBI_ResultType = Table
```

- **`dataCategory: Time` and `isKey` make it the date table.** Without them, `DATEADD`, `TOTALYTD` and the others can be wrong without any error.
- Remove the columns nobody will use. Keep the three hidden numbers: they put the months and weekdays in order.

## 5. Connect it

| Date in the fact | Relationship with `Calendar[Date]` |
|---|---|
| The main one (`fact_sales[Order Date]`) | Active |
| Any other (`fact_sales[Delivery Date]`) | Inactive, used with `USERELATIONSHIP` |
| The month of a monthly target (`fact_target[Month]`) | Active, with the first day of the month in the column |

```tmdl
relationship fact_sales_Calendar
	fromColumn: fact_sales.'Order Date'
	toColumn: Calendar.Date

relationship fact_sales_Calendar_Delivery
	isActive: false
	fromColumn: fact_sales.'Delivery Date'
	toColumn: Calendar.Date
```

Never connect a column that includes the time: only midnight would match.

## 6. Count business days

Subtract the two indexes. In a calculated column of the fact:

```dax
VAR _ordered   = LOOKUPVALUE ( 'Calendar'[Business Day Index], 'Calendar'[Date], fact_sales[Order Date] )
VAR _delivered = LOOKUPVALUE ( 'Calendar'[Business Day Index], 'Calendar'[Date], fact_sales[Delivery Date] )
RETURN
    IF ( NOT ISBLANK ( _ordered ) && NOT ISBLANK ( _delivered ), _delivered - _ordered )
```

- The day of the order is not counted. Ordered on Friday and delivered on Monday is 1.
- An order on a Saturday has the index of Friday, so the count starts on Monday.
- Not delivered yet: blank, not a number.
- **A date missing, or outside the calendar: also blank.** Check the two indexes, not the dates: in a subtraction, DAX treats a blank index as zero and returns a wrong number with no error.
- Delivered and still blank means that the calendar does not cover a date, or that the order date is missing. Count those rows, and fix the calendar or the source.
- In DAX, write `'Calendar'` with quotes: `CALENDAR` is also a function.

The same index gives the part of the month already worked, for a target in an open month.

## Optional: weeks, retail and other calendars

The table above serves the classic functions (`TOTALYTD ( ..., 'Calendar'[Date] )`), which only know calendars of normal months. For weeks, 4-4-5 or 13 months, there is [calendar-based time intelligence](https://learn.microsoft.com/power-bi/transform-model/desktop-time-intelligence): you say what each column means (year, month, week...), and the functions receive the calendar by its name, as in `TOTALWTD ( [Invoiced Revenue], 'Retail' )`.

**Microsoft recommends it, and it is in preview** (checked on 2026-12-31). Agree on it with the team, and record it in `CONVENTIONS.md`.

1. The person turns on **Enhanced DAX Time Intelligence** in the preview features of Desktop.
2. Add the columns of the weeks to the script. A week needs its year: `2026-W05`, not `5`.
3. In **Calendar options** of the table, create the calendar and give each column its category. With this table: `Year` is Year, `Year Month` is Month, `Month` and `Month Short` are Month of Year, `Quarter` is Quarter of Year, `Date` is Date.
4. Run **Validate data**, save, and review the `calendar` block that appears in `Calendar.tmdl`.

- **Do not tag what the calculation should respect.** A filter on a tagged column can be removed by these functions. A filter on a column that is not tagged stays.
- Its name is unique in the model, so it cannot be the name of another calendar.
- It does not work in composite models or live connections, and row-level security on the same table can give unexpected results.
- Keep the table marked as date table: the existing measures still need it.

## Optional: warn about incomplete history

A measure that moves dates forward (cash expected = order date + term) has less data in its first months, because older orders were never loaded. If the project has one, add this column to the record and to the types in the script, and to the TMDL:

```powerquery
History May Be Incomplete = day < Date.AddDays(FirstLoadedDay, LongestTerm)
```

It only marks the days. The measures and pages that use them still have to say it.

## Gate: how to deliver

1. **Before:** list each file to create, change or delete, and wait for the approval.
2. **After:** ask the person to open the project in Desktop, refresh it and check:

   | Check | Expected |
   |---|---|
   | Number of rows | 365 for each year, 366 for a leap year |
   | Icon of the table | Date table |
   | **Two holidays that move, in every year** (e.g. Good Friday) | `Is Business Day` = No |
   | A month counted by hand | Last index − last index of the month before = its business days |
   | A visual by `Year Month` | In order of time, not alphabetical |
   | List of tables | No `holidays` |

3. Suggest the commit: `:bricks: model(calendar): add calendar with local holidays and business days`.
