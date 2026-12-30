"""Generates measure-catalog.xlsx from measure-catalog.csv and bus-matrix.md.

The CSV is the source of truth (it has a diff in Git). The Excel is the reading
version for the business: never edit the .xlsx by hand, run this script again
after every change.

Usage, at the repository root:
    python .claude/skills/bus-matrix/generate_excel.py --project "My project" \
        --source "Steering meeting minutes, 2026-01-31 (CEO and CFO)"
"""
import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

FONT = "Arial"
BLUE = "1F3864"
STATUS_COLORS = {
    "Pending": "FFE699",
    "Approved": "C6EFCE",
    "Created": "BDD7EE",
    "Validated": "A9D08E",
}
BORDER = Border(*(Side(style="thin", color="BFBFBF"),) * 4)

# The 25 catalog columns, in order (see SKILL.md, step 4)
CATALOG_COLUMNS = [
    "ID", "Measure", "Type", "Process", "Folder", "Business Definition", "Calculation",
    "DAX (draft)", "Fact Table", "Columns Used", "Measures Used", "Grain",
    "Valid Dimensions", "Invalid Dimensions", "Additivity", "Date Relationship",
    "Filters and Exceptions", "Format", "Business Question", "Page", "Owner", "Source",
    "Reference Value", "Status", "Notes",
]

# "Measures" sheet: the business view, with no DAX or column names
BUSINESS_COLUMNS = [
    ("ID", 7), ("Measure", 30), ("Page", 24), ("Business Definition", 50),
    ("Business Question", 38), ("Calculation", 50), ("Filters and Exceptions", 42),
    ("Owner", 12), ("Status", 11), ("Reference Value", 22), ("Notes", 60),
]
OPEN_ITEM_COLUMNS = [
    ("ID", 7), ("Measure", 30), ("Page", 24), ("Owner", 12), ("Status", 11),
    ("Reason", 26), ("Notes", 80),
]


def parse_args():
    p = argparse.ArgumentParser(description="Generate the measure catalog Excel from the CSV.")
    p.add_argument("--project", default="Power BI project", help="Project name shown in the Read me sheet")
    p.add_argument("--source", default="Approved definitions in AGENTS.md and the meeting minutes.",
                   help="Source of the rules shown in the Read me sheet")
    p.add_argument("--folder", default="context/silver", help="Folder with the catalog files (default: context/silver)")
    p.add_argument("--delimiter", default=";", help="CSV delimiter (default: ;)")
    return p.parse_args()


def read_catalog(path, delimiter):
    if not path.exists():
        sys.exit(f"{path} not found. Run this script at the repository root.")
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        rows = list(reader)
        columns = list(reader.fieldnames or [])
    if not rows:
        sys.exit(f"{path} is empty")
    missing = [c for c in CATALOG_COLUMNS if c not in columns]
    if missing:
        sys.exit(f"{path}: missing column(s): {', '.join(missing)}. Fix the CSV (or check --delimiter).")
    for number, row in enumerate(rows, start=1):
        if None in row or None in row.values():
            sys.exit(f"{path}: record {number} ({row.get('ID')}) has the wrong number of fields. Check the quotes.")
        if row["Status"] not in STATUS_COLORS:
            sys.exit(f"{path}: {row['ID']} has an invalid Status '{row['Status']}'. "
                     f"Use: {', '.join(STATUS_COLORS)}.")
    return columns, rows


def read_bus_matrix(path):
    """Reads the table in the '## 2.' section of bus-matrix.md."""
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8-sig")
    section = re.search(r"^## 2\.[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not section:
        return []
    table = []
    for line in section.group(1).splitlines():
        line = line.strip()
        if not line.startswith("|") or re.fullmatch(r"\|[-| :]+\|", line):
            continue
        table.append([c.strip() for c in line.strip("|").split("|")])
    return table


def write_header(ws, names_widths, row=1):
    for i, (name, width) in enumerate(names_widths, start=1):
        c = ws.cell(row=row, column=i, value=name)
        c.font = Font(name=FONT, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=BLUE)
        c.alignment = Alignment(vertical="center", wrap_text=True)
        c.border = BORDER
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[row].height = 30


def write_text(cell, value):
    """Writes text as text: a DAX draft starting with '=' must not become a formula."""
    cell.value = value
    if isinstance(value, str) and value.startswith("="):
        cell.data_type = "s"


def write_table(ws, columns, rows, first_row=2):
    names = [n for n, _ in columns]
    write_header(ws, columns, first_row - 1)
    for r, item in enumerate(rows, start=first_row):
        for c, name in enumerate(names, start=1):
            cell = ws.cell(row=r, column=c)
            write_text(cell, item.get(name, ""))
            cell.font = Font(name=FONT, size=10, bold=(name == "Measure"))
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
            if name == "Status" and item.get(name) in STATUS_COLORS:
                cell.fill = PatternFill("solid", fgColor=STATUS_COLORS[item[name]])
    last = first_row + len(rows) - 1
    ws.auto_filter.ref = f"A{first_row - 1}:{get_column_letter(len(names))}{max(last, first_row)}"
    ws.freeze_panes = ws.cell(row=first_row, column=3)
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{first_row - 1}:{first_row - 1}"


def write_read_me(ws, rows, project, source):
    ws.column_dimensions["A"].width = 24
    ws.column_dimensions["B"].width = 90
    ws["A1"] = f"{project}: measure catalog"
    ws["A1"].font = Font(name=FONT, size=16, bold=True, color=BLUE)
    counts = {}
    for row in rows:
        counts[row["Status"]] = counts.get(row["Status"], 0) + 1
    info = [
        ("What it is", "The list of every number in the report: what each one means, the question it "
                       "answers, the page it appears on and who decides its definition."),
        ("Source of the rules", source),
        ("Generated on", date.today().isoformat()),
        ("Do not edit this file", "It is generated from measure-catalog.csv. Change requests go to the BI "
                                  "team, who update the CSV and generate the Excel again."),
        ("", ""),
        ("Sheets", ""),
        ("Measures", "The business view: definition, question, page, owner and status."),
        ("Open items", "What needs a business decision before it is built."),
        ("Bus matrix", "Which numbers can be sliced by which filters (X = yes, — = no)."),
        ("Technical detail", "Every catalog column, including the DAX draft. For the BI team."),
        ("", ""),
        ("Status", "Count"),
    ] + [(s, counts.get(s, 0)) for s in STATUS_COLORS] + [("Total", len(rows))]
    for i, (label, value) in enumerate(info, start=3):
        ws.cell(row=i, column=1, value=label).font = Font(name=FONT, bold=True)
        cell = ws.cell(row=i, column=2, value=value)
        cell.font = Font(name=FONT)
        cell.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left")
        if label in STATUS_COLORS:
            ws.cell(row=i, column=1).fill = PatternFill("solid", fgColor=STATUS_COLORS[label])
    ws.sheet_view.showGridLines = False


def write_bus_matrix(ws, matrix):
    if not matrix:
        ws["A1"] = "bus-matrix.md not found, or it has no '## 2.' section with the matrix"
        return
    widths = [24, 16] + [16] * (len(matrix[0]) - 2)
    write_header(ws, list(zip(matrix[0], widths)))
    for r, line in enumerate(matrix[1:], start=2):
        for c, value in enumerate(line, start=1):
            value = re.sub(r"\s*[¹²³⁴⁵⁶⁷⁸⁹⁰]+", "", value.replace("**", ""))
            cell = ws.cell(row=r, column=c, value=value)
            cell.font = Font(name=FONT, bold=(c == 1))
            cell.border = BORDER
            cell.alignment = Alignment(horizontal="left" if c <= 2 else "center",
                                       vertical="center", wrap_text=True)
            if c > 2:
                cell.fill = PatternFill("solid", fgColor="C6EFCE" if value.startswith("X") else "F2F2F2")
    note = ws.cell(row=len(matrix) + 2, column=1,
                   value="X = the number can be sliced by that filter. — = it cannot. "
                         "The reason for each exception is in bus-matrix.md.")
    note.font = Font(name=FONT, italic=True)
    ws.freeze_panes = "B2"


def find_open_items(rows):
    items = []
    for row in rows:
        reasons = []
        if row["Status"] == "Pending":
            reasons.append("Definition pending")
        if "to be created" in row["Notes"].lower():
            reasons.append("Column to be created in the model" if row["Type"] == "Calculated column"
                           else "Depends on an object to be created in the model")
        if reasons:
            items.append({**row, "Reason": "; ".join(reasons)})
    return items


def main():
    args = parse_args()
    folder = Path(args.folder)
    output = folder / "measure-catalog.xlsx"
    columns, rows = read_catalog(folder / "measure-catalog.csv", args.delimiter)

    wb = Workbook()
    wb.active.title = "Read me"
    write_read_me(wb.active, rows, args.project, args.source)
    write_table(wb.create_sheet("Measures"), BUSINESS_COLUMNS, rows)
    open_items = find_open_items(rows)
    write_table(wb.create_sheet("Open items"), OPEN_ITEM_COLUMNS, open_items)
    write_bus_matrix(wb.create_sheet("Bus matrix"), read_bus_matrix(folder / "bus-matrix.md"))
    write_table(wb.create_sheet("Technical detail"),
                [(c, 45 if c.startswith("DAX") else 22) for c in columns], rows)

    wb.save(output)
    print(f"{output}: {len(rows)} measures, {len(open_items)} open items")


if __name__ == "__main__":
    main()
