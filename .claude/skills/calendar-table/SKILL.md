---
name: calendar-table
description: Creates the standard Calendar table of a Power BI model in Power Query (M), with local holidays, business day flag and business day index, marked as a date table, by editing the TMDL of the PBIP with or without MCP. Use whenever the request involves a calendar table, date table, time dimension, business days or holidays. Never create a calendar from scratch, use this script.
---

# Calendar table

The calendar always has the same format. Do not invent another one, such as `CALENDAR ( MIN, MAX )` over the fact, which leaves incomplete years: use the script below and adjust only the parameters, following the business rules in `AGENTS.md`.

- **Business day** = Monday to Friday, except the holidays in the `holidays` table.
  - Confirm the rule in `AGENTS.md`: being open on a Saturday does not make it a business day unless the business says so.
  - Confirm whether optional holidays count as closed days.
- **Business days between two dates** = `Business Day Index` of the end date − `Business Day Index` of the start date. It is the basis for **on-time** indicators and for the **pro-rata target** of the open month.
- **Period:** complete years, covering every fact, target and calculated future date.
  - Conservative upper limit: last date in the facts + longest term (e.g. payment term in `dim_contract`).
  - If the data or the terms change, check the fact dates and the longest term again, and adjust the parameters to include the last year needed.
  - Also check that the holidays cover every year in the period.
- **Potentially incomplete history (optional column):** when a measure shifts dates forward (e.g. cash receipt = order date + term), the first months of the calendar may lack transactions from before the first loaded date.
  - The column flags the period from the first loaded date up to first loaded date + longest term.
  - It does not recover the history or create automatic alerts: measures and visuals, including totals that cover those dates, must state the limitation.
  - Review the flagged period if the history or the terms change. If no measure shifts dates, remove the column and its M step.

> `fact_sales`, `fact_target`, `Order Date` and `Delivery Date` are **examples**. Replace them with the real names from the project.

## Before using this script

- **Is there already a shared date table at the source?** Prefer it, provided that it covers the period, has no gaps and has the business day columns the project needs.
- **Fiscal year and weeks:** they are business definitions. If the year does not start in January, or if there are 4-4-5 weeks, ask, and add the fiscal columns to the script.
- **Time zone:** if the fact has timestamps in UTC, agree on the business time zone before extracting the date.
- **Direct Lake:** tables there do not use Power Query. Create the calendar upstream, with the same columns.

## Before editing

1. **Without MCP, Power BI Desktop must be closed.**
2. If the model still has an old calendar (DAX with `CALENDAR` or `CALENDARAUTO`) or `LocalDateTable_*` tables, say so and propose the replacement. To remove auto date/time, follow the `data-modeling` skill, step 3.
3. Check that the fact's date-only columns exist (e.g. `fact_sales[Order Date]` and `fact_sales[Delivery Date]`, with no time). If they do not, create them first through the `data-modeling` skill, step 2.

### Parameters to adjust

| Parameter | Where | What to set |
|---|---|---|
| `StartDate`, `EndDate` | M script | First day of the first year, last day of the last year |
| `Culture` | M script | Language of month and weekday names (e.g. `"en-US"`, `"pt-PT"`) |
| `IncompleteFrom`, `IncompleteTo` | M script | Period with potentially incomplete history |
| Holidays file path | `holidays` expression | CSV with `Date`, `Holiday`, `Scope`; prefer a folder parameter over a hard-coded path |
| `formatString` of the dates | TMDL | The project's date format |
| `Date.DayOfWeek` start and weekend test | M script | Only if the country's weekend is not Saturday and Sunday |

## Step 1: `holidays` becomes a query that is not loaded

`holidays` only feeds the calendar. It must not appear in the model as a table.

1. Delete `tables/holidays.tmdl`, the line `ref table holidays` in `model.tmdl` and any relationship of `holidays` in `relationships.tmdl`.
2. In `definition/expressions.tmdl` (create the file if it does not exist), add the query as an expression. Copy the **CSV path** from the old partition:

```tmdl
expression holidays =
		let
		    Source = Csv.Document(File.Contents("<path>\holidays.csv"), [Delimiter = ",", Columns = 3, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
		    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
		    Types = Table.TransformColumnTypes(Headers, {{"Date", type date}, {"Holiday", type text}, {"Scope", type text}})
		in
		    Types

	annotation PBI_ResultType = Table
```

## Step 2: the `Calendar` table

- Create `tables/Calendar.tmdl` with the content below and add `ref table Calendar` to `model.tmdl`.
- If a `Calendar` already exists, adapt the existing table, preserving its `lineageTag`s, measures, relationships and other compatible customizations.

```tmdl
table Calendar
	dataCategory: Time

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

	column 'Month Number'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Month Number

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

	column 'Year Month Number'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Year Month Number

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

	column 'Quarter Number'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Quarter Number

	column Quarter
		dataType: string
		summarizeBy: none
		sourceColumn: Quarter
		sortByColumn: 'Quarter Number'

	column Day
		dataType: int64
		formatString: 0
		summarizeBy: none
		sourceColumn: Day

	column 'Weekday Number'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Weekday Number

	column 'Weekday'
		dataType: string
		summarizeBy: none
		sourceColumn: Weekday
		sortByColumn: 'Weekday Number'

	column 'Is Weekend'
		dataType: boolean
		formatString: """Yes"";""Yes"";""No"""
		summarizeBy: none
		sourceColumn: Is Weekend

	column Holiday
		dataType: string
		summarizeBy: none
		sourceColumn: Holiday

	column 'Is Holiday'
		dataType: boolean
		formatString: """Yes"";""Yes"";""No"""
		summarizeBy: none
		sourceColumn: Is Holiday

	column 'Is Business Day'
		dataType: boolean
		formatString: """Yes"";""Yes"";""No"""
		summarizeBy: none
		sourceColumn: Is Business Day

	column 'Business Day Index'
		dataType: int64
		formatString: 0
		isHidden
		summarizeBy: none
		sourceColumn: Business Day Index

	/// Flags dates on which measures that shift dates forward may be incomplete, because transactions before the first loaded date are missing. Does not guarantee the completeness of other periods or create automatic alerts in visuals.
	column 'Potentially Incomplete History'
		dataType: boolean
		formatString: """Yes"";""Yes"";""No"""
		summarizeBy: none
		sourceColumn: Potentially Incomplete History

	hierarchy 'Year > Quarter > Month > Day'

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
				    // Period: complete years, including calculated future dates.
				    StartDate = #date(2025, 1, 1),
				    EndDate = #date(2027, 12, 31),
				    Culture = "en-US",
				    IncompleteFrom = #date(2025, 1, 1),
				    IncompleteTo = #date(2025, 4, 30),
				    Capitalize = (t as text) as text => Text.Upper(Text.Start(t, 1)) & Text.Middle(t, 1),
				    Holidays = Table.Buffer(Table.Distinct(holidays, {"Date"})),
				    Dates = List.Dates(StartDate, Duration.Days(EndDate - StartDate) + 1, #duration(1, 0, 0, 0)),
				    Base = Table.FromList(Dates, Splitter.SplitByNothing(), type table [Date = date]),
				    Year = Table.AddColumn(Base, "Year", each Date.Year([Date]), Int64.Type),
				    MonthNumber = Table.AddColumn(Year, "Month Number", each Date.Month([Date]), Int64.Type),
				    Month = Table.AddColumn(MonthNumber, "Month", each Capitalize(Date.MonthName([Date], Culture)), type text),
				    MonthShort = Table.AddColumn(Month, "Month Short", each Text.Start([Month], 3), type text),
				    YearMonthNumber = Table.AddColumn(MonthShort, "Year Month Number", each [Year] * 100 + [Month Number], Int64.Type),
				    YearMonth = Table.AddColumn(YearMonthNumber, "Year Month", each [Month Short] & "/" & Text.From([Year]), type text),
				    StartOfMonth = Table.AddColumn(YearMonth, "Start of Month", each Date.StartOfMonth([Date]), type date),
				    QuarterNumber = Table.AddColumn(StartOfMonth, "Quarter Number", each Date.QuarterOfYear([Date]), Int64.Type),
				    Quarter = Table.AddColumn(QuarterNumber, "Quarter", each "Q" & Text.From([Quarter Number]), type text),
				    Day = Table.AddColumn(Quarter, "Day", each Date.Day([Date]), Int64.Type),
				    WeekdayNumber = Table.AddColumn(Day, "Weekday Number", each Date.DayOfWeek([Date], Day.Monday) + 1, Int64.Type),
				    Weekday = Table.AddColumn(WeekdayNumber, "Weekday", each Capitalize(Date.DayOfWeekName([Date], Culture)), type text),
				    IsWeekend = Table.AddColumn(Weekday, "Is Weekend", each [Weekday Number] >= 6, type logical),
				    JoinHolidays = Table.NestedJoin(IsWeekend, {"Date"}, Holidays, {"Date"}, "F", JoinKind.LeftOuter),
				    Holiday = Table.AddColumn(JoinHolidays, "Holiday", each if Table.IsEmpty([F]) then null else [F]{0}[Holiday], type nullable text),
				    WithoutJoin = Table.RemoveColumns(Holiday, {"F"}),
				    IsHoliday = Table.AddColumn(WithoutJoin, "Is Holiday", each [Holiday] <> null, type logical),
				    IsBusinessDay = Table.AddColumn(IsHoliday, "Is Business Day", each not [Is Weekend] and not [Is Holiday], type logical),
				    BusinessDays = List.Buffer(Table.SelectRows(IsBusinessDay, each [Is Business Day])[Date]),
				    BusinessDayIndex = Table.AddColumn(IsBusinessDay, "Business Day Index", each List.Count(List.Select(BusinessDays, (d) => d <= [Date])), Int64.Type),
				    IncompleteHistory = Table.AddColumn(BusinessDayIndex, "Potentially Incomplete History", each [Date] >= IncompleteFrom and [Date] <= IncompleteTo, type logical),
				    Sorted = Table.Sort(IncompleteHistory, {{"Date", Order.Ascending}})
				in
				    Sorted

	annotation PBI_ResultType = Table
```

- The lines `isKey` in `Date` and `dataCategory: Time` in the table **mark the Calendar as a date table**. Do not remove them: without them, time intelligence functions (`DATEADD`, `TOTALYTD`) do not work properly.

## Step 3: relationships with the calendar

In `relationships.tmdl`:

```tmdl
relationship fact_sales_Calendar
	fromColumn: fact_sales.'Order Date'
	toColumn: Calendar.Date

relationship fact_sales_Calendar_Delivery
	isActive: false
	fromColumn: fact_sales.'Delivery Date'
	toColumn: Calendar.Date

relationship fact_target_Calendar
	fromColumn: fact_target.Month
	toColumn: Calendar.Date
```

- The fact's main date is **active**. Every secondary date (e.g. delivery) stays **inactive**: it only enters a measure with `USERELATIONSHIP`.
- For a monthly fact, `Month` is always day 1 of the month. It answers by month and year, never by day.
- Never relate a `Date/Time` column (with time) to the calendar.

## How to use the business day index

- In DAX, always write the table name in single quotes (`'Calendar'`): `CALENDAR` is also a DAX function.

Business days between two dates of a row (calculated column in the fact, or row context in a measure):

```dax
VAR _StartIndex = LOOKUPVALUE ( 'Calendar'[Business Day Index], 'Calendar'[Date], fact_sales[Order Date] )
VAR _EndIndex = LOOKUPVALUE ( 'Calendar'[Business Day Index], 'Calendar'[Date], fact_sales[Delivery Date] )
RETURN _EndIndex - _StartIndex
```

- If the start date falls on a Saturday, the index is that of the previous Friday, so counting starts on Monday.
- Pending items (blank end date) do not enter the calculation.

## Gate: how to deliver

1. Before editing, say what you will create, delete and change, file by file, and wait for approval.
2. After editing, ask the person to open the PBIP in Desktop and check that:
   - the Calendar shows the date table icon and covers the expected period and number of rows (365 per year, 366 in leap years);
   - for **each year** of the period, a few movable local holidays (e.g. Carnival, Good Friday, Corpus Christi, Thanksgiving) that fall on weekdays have `Is Business Day = No`;
   - `Potentially Incomplete History`, if kept, is `Yes` on the first and last flagged dates and `No` on the following day;
   - a visual by `Year Month` shows the months in order (Jan, Feb, Mar…), not alphabetically;
   - `holidays` no longer appears in the table list.
3. Ask the person to check the Git diff and suggest the commit: `:bricks: model(calendar): add calendar with local holidays and business days`.
