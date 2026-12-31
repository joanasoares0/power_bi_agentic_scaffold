"""Turns measure-catalog.csv and bus-matrix.md into measure-catalog.xlsx, for the business to read.

The two text files are the source. The Excel is replaced each time: nothing written in it by hand survives.

    python .claude/skills/bus-matrix/generate_excel.py --project "My project" --source "Minutes 2026-01-31"
"""
import argparse
import csv
import re
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# The catalog: every column, in the order of the file, and its width in the "Technical detail" sheet
CATALOG = {
    "ID": 8, "Measure": 28, "Type": 18, "Process": 18, "Folder": 16, "Business Definition": 48,
    "Calculation": 48, "DAX (draft)": 56, "Fact Table": 18, "Columns Used": 40, "Measures Used": 30,
    "Grain": 14, "Valid Dimensions": 34, "Invalid Dimensions": 34, "Additivity": 15,
    "Date Relationship": 24, "Filters and Exceptions": 40, "Format": 14, "Business Question": 40,
    "Page": 20, "Owner": 18, "Source": 26, "Reference Value": 20, "Status": 12, "Notes": 48,
}
FOR_THE_BUSINESS = [
    "ID", "Measure", "Business Definition", "Business Question", "Calculation", "Filters and Exceptions",
    "Page", "Owner", "Status", "Reference Value", "Notes",
]
FOR_THE_MEETING = ["ID", "Measure", "Why it is open", "Notes", "Owner", "Page", "Status"]

STATUS_FILL = {"Pending": "FCE8B2", "Approved": "D5EBD0", "Created": "CFE2F3", "Validated": "93C47D"}
HEADER_FILL, YES_FILL, NO_FILL = "2F4858", "D5EBD0", "EDEDED"
THIN_LINE = Side(style="thin", color="C9CED3")


class CatalogError(SystemExit):
    """Something to correct in the source files. Ends the script with the message."""


@dataclass
class Cell:
    """How one cell looks. The defaults are those of normal text in a table."""

    bold: bool = False
    color: str = "1B1B1B"
    fill: str | None = None
    centered: bool = False
    boxed: bool = True
    size: int = 10

    def put(self, sheet, row: int, column: int, value):
        cell = sheet.cell(row, column)
        cell.value = value
        if isinstance(value, str):
            cell.data_type = "s"  # a draft that starts with "=" is text, not a formula
        cell.font = Font(name="Arial", size=self.size, bold=self.bold, color=self.color)
        cell.alignment = Alignment(
            wrap_text=True, vertical="center" if self.centered else "top",
            horizontal="center" if self.centered else "left",
        )
        if self.fill:
            cell.fill = PatternFill("solid", fgColor=self.fill)
        if self.boxed:
            cell.border = Border(left=THIN_LINE, right=THIN_LINE, top=THIN_LINE, bottom=THIN_LINE)


HEADER = Cell(bold=True, color="FFFFFF", fill=HEADER_FILL)


# --- Reading the source files ---

def load_catalog(path: Path, delimiter: str) -> list[dict]:
    if not path.is_file():
        raise CatalogError(f"{path} does not exist. Run this from the root of the repository, or use --folder.")
    with path.open(encoding="utf-8-sig", newline="") as file:
        lines = [line for line in csv.reader(file, delimiter=delimiter) if line]
    if len(lines) < 2:
        raise CatalogError(f"{path} has no measures.")

    header, *body = lines
    absent = [name for name in CATALOG if name not in header]
    if absent:
        raise CatalogError(f"{path}: column(s) not found: {', '.join(absent)}. Is the delimiter '{delimiter}'?")

    measures, problems = [], []
    for line in body:
        if len(line) != len(header):
            problems.append(f"{line[0]}: {len(line)} fields instead of {len(header)}. Check its quotes")
            continue
        measure = dict(zip(header, line))
        if measure["Status"] not in STATUS_FILL:
            problems.append(f"{measure['ID']}: '{measure['Status']}' is not a status ({', '.join(STATUS_FILL)})")
        measures.append(measure)
    repeated = [name for name, times in Counter(m["ID"] for m in measures).items() if times > 1]
    if repeated:
        problems.append(f"ID used more than once: {', '.join(repeated)}")
    if problems:
        raise CatalogError(f"{path}:\n  " + "\n  ".join(problems))
    return measures


def load_matrix(path: Path) -> list[list[str]]:
    """The first table after the title "## 2." of bus-matrix.md. Empty if there is none."""
    table, inside = [], False
    for line in path.read_text(encoding="utf-8-sig").splitlines() if path.is_file() else []:
        if line.startswith("## "):
            inside = line.startswith("## 2.")
        elif inside and line.lstrip().startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                # Without bold marks and without the numbers that point to the notes
                table.append([re.sub(r"\*\*|\s*[⁰¹²³⁴⁵⁶⁷⁸⁹]+", "", cell) for cell in cells])
        elif inside and table:
            break
    return table


def why_open(measure: dict) -> str:
    reasons = []
    if measure["Status"] == "Pending":
        reasons.append("Definition not approved")
    if "to be created" in measure["Notes"].lower():
        reasons.append("Needs something that is not in the model yet")
    return ". ".join(reasons)


# --- Writing the sheets ---

def ready_to_print(sheet, freeze: str):
    sheet.freeze_panes = freeze
    sheet.print_title_rows = "1:1"
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToHeight = 0  # as many pages as needed, one page wide
    sheet.sheet_properties.pageSetUpPr.fitToPage = True


def add_list(book: Workbook, title: str, names: list[str], rows: list[dict]):
    sheet = book.create_sheet(title)
    for column, name in enumerate(names, 1):
        HEADER.put(sheet, 1, column, name)
        sheet.column_dimensions[get_column_letter(column)].width = CATALOG.get(name, 34)
        for row, item in enumerate(rows, 2):
            value = item[name]
            fill = STATUS_FILL[value] if name == "Status" else None
            Cell(bold=name == "Measure", fill=fill).put(sheet, row, column, value)
    sheet.auto_filter.ref = f"A1:{get_column_letter(len(names))}{len(rows) + 1}"
    ready_to_print(sheet, "C2")


def add_matrix(book: Workbook, table: list[list[str]]):
    sheet = book.create_sheet("Bus matrix")
    if not table:
        Cell(boxed=False).put(sheet, 1, 1, "No matrix: bus-matrix.md has no table in its section 2.")
        return
    for row, cells in enumerate(table, 1):
        for column, text in enumerate(cells, 1):
            if row == 1:
                sheet.column_dimensions[get_column_letter(column)].width = 24 if column == 1 else 17
                HEADER.put(sheet, row, column, text)
            elif column <= 2:  # process and grain
                Cell(bold=column == 1).put(sheet, row, column, text)
            else:
                Cell(fill=YES_FILL if text.upper().startswith("X") else NO_FILL, centered=True).put(sheet, row, column, text)
    Cell(boxed=False).put(sheet, len(table) + 2, 1, "X: can be filtered. —: cannot (reasons in bus-matrix.md)")
    ready_to_print(sheet, "B2")


def fill_read_me(sheet, project: str, source: str, measures: list[dict]):
    sheet.title = "Read me"
    sheet.sheet_view.showGridLines = False
    sheet.column_dimensions["A"].width, sheet.column_dimensions["B"].width = 22, 95
    Cell(bold=True, size=15, boxed=False).put(sheet, 1, 1, project)
    sheet["A1"].alignment = Alignment(wrap_text=False)

    how_many = Counter(measure["Status"] for measure in measures)
    lines = [
        ("What this is", "The numbers of the report: what each one means, who decided it and where it appears."),
        ("Rules approved in", source),
        ("Generated on", date.today().isoformat()),
        ("To change something", "Tell the BI team. This file is a copy, and the next one replaces it."),
        None,
        ("Measures", "Start here: every number, in business words."),
        ("Open items", "What still needs a decision, or something to be created."),
        ("Bus matrix", "Which numbers respond to which filters."),
        ("Technical detail", "For the BI team."),
        None,
        *((status, how_many[status]) for status in STATUS_FILL),
        ("Total", len(measures)),
    ]
    for row, line in enumerate(lines, 3):
        if line:
            Cell(bold=True, boxed=False, fill=STATUS_FILL.get(line[0])).put(sheet, row, 1, line[0])
            Cell(boxed=False).put(sheet, row, 2, line[1])


def main():
    options = argparse.ArgumentParser(description="Generates measure-catalog.xlsx for the business to read.")
    options.add_argument("--project", default="Measure catalog", help="title of the first sheet")
    options.add_argument("--source", default="AGENTS.md and the minutes of the project", help="where the rules were approved")
    options.add_argument("--folder", type=Path, default=Path("context/silver"), help="where the files are")
    options.add_argument("--delimiter", default=";", help="what separates the fields of the CSV")
    chosen = options.parse_args()

    measures = load_catalog(chosen.folder / "measure-catalog.csv", chosen.delimiter)
    pending = [{**m, "Why it is open": why_open(m)} for m in measures if why_open(m)]

    book = Workbook()
    fill_read_me(book.active, chosen.project, chosen.source, measures)
    add_list(book, "Measures", FOR_THE_BUSINESS, measures)
    add_list(book, "Open items", FOR_THE_MEETING, pending)
    add_matrix(book, load_matrix(chosen.folder / "bus-matrix.md"))
    add_list(book, "Technical detail", list(CATALOG), measures)

    target = chosen.folder / "measure-catalog.xlsx"
    book.save(target)
    print(f"{target}: {len(measures)} measures, {len(pending)} open items")


if __name__ == "__main__":
    main()
