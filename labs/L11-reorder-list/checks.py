"""The checks of this lab. Each one works out the right answer from the stock file itself, then compares it with yours,
or opens the workbook you saved with openpyxl and looks inside."""
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_FILE = "data/stock_count_july.xlsx"
_beans = pd.read_excel(_FILE, sheet_name="Beans", header=2, usecols="A:E").dropna(how="all")
for _c in ("on_hand_kg", "reorder_level_kg"):
    _beans[_c] = _beans[_c].astype(str).str.replace(" kg", "").astype(float)
_low = _beans[_beans["on_hand_kg"] < _beans["reorder_level_kg"]].copy()
_low["short_kg"] = _low["reorder_level_kg"] - _low["on_hand_kg"]
_supplies = pd.read_excel(_FILE, sheet_name="Supplies", header=2, usecols="A:E")
_low_supplies = _supplies[_supplies["on_hand"] < _supplies["reorder_level"]]
_COLUMNS = ["coffee", "on_hand_kg", "reorder_level_kg", "short_kg"]

_EXPECT = {
    1: (len(_low), "Read with header=2 and usecols=\"A:E\", drop the blank row, remove \" kg\" and use astype(float), then keep the rows where on_hand_kg < reorder_level_kg."),
    2: (round(float(_low["short_kg"].sum()), 2), "short_kg = reorder_level_kg - on_hand_kg for the low beans only, then sum()."),
    6: (sorted(_low_supplies["item"]), "Read the Supplies sheet with header=2 and usecols=\"A:E\", keep on_hand < reorder_level, and make a list of the item column."),
}


def _book(number, path, name):
    path = Path(str(path)) if path is not None else None
    if path is None or not path.exists():
        raise NotYet(f"Question {number}: the file {name} is not there yet. Write it into the output folder and put its path in the answer.")
    return load_workbook(path)


def _fixed(value):
    return str(value).replace(" ", "").upper()


def _data_rows(sheet):
    return [r for r in sheet.iter_rows(min_row=2, values_only=True) if r[0] not in (None, "Total")]


def check(number, answer):
    if number in _EXPECT:
        expected, hint = _EXPECT[number]
        if answer is None:
            raise NotYet(f"Question {number}: no answer yet. {hint}")
        if isinstance(expected, list):
            ok = isinstance(answer, (list, tuple)) and sorted(answer) == expected
        elif isinstance(expected, float):
            ok = isinstance(answer, (int, float)) and abs(float(answer) - expected) < 0.005
        else:
            ok = answer == expected
        if not ok:
            raise NotYet(f"Question {number}: not yet. {hint}")
        print(f"Question {number}: Correct.")
    elif number == 3:
        book = _book(3, answer, "output/reorder-july.xlsx")
        want = set(_low["supplier"])
        if set(book.sheetnames) != want:
            raise NotYet(f"Question 3: the sheets must be named after the suppliers of the low beans: {sorted(want)}. Yours: {book.sheetnames}.")
        for supplier, part in _low.groupby("supplier"):
            sheet = book[supplier]
            header = [c.value for c in sheet[1]]
            if header != _COLUMNS:
                raise NotYet(f"Question 3: the sheet {supplier} should start with the columns {_COLUMNS} and no row numbers (index=False). Yours: {header}.")
            if len(_data_rows(sheet)) != len(part):
                raise NotYet(f"Question 3: the sheet {supplier} should hold {len(part)} beans, not {len(_data_rows(sheet))}.")
        print("Question 3: Correct. One sheet for each supplier.")
    elif number == 4:
        book = _book(4, answer, "output/reorder-july.xlsx")
        for sheet in book.worksheets:
            for cell in sheet[1]:
                if not cell.font.bold:
                    raise NotYet(f"Question 4: the header of the sheet {sheet.title} is not bold on every cell. cell.font = Font(bold=True)")
                if cell.fill.fill_type != "solid":
                    raise NotYet(f"Question 4: give the header of the sheet {sheet.title} a coloured fill: cell.fill = PatternFill(\"solid\", fgColor=\"4B2E1E\")")
            width = sheet.column_dimensions["A"].width
            if not width or width < 22:
                raise NotYet(f"Question 4: column A of the sheet {sheet.title} is too narrow for the coffee names. sheet.column_dimensions[\"A\"].width = 26")
            if sheet.freeze_panes != "A2":
                raise NotYet(f"Question 4: freeze the header row of the sheet {sheet.title}: sheet.freeze_panes = \"A2\"")
        print("Question 4: Correct. Every sheet looks finished.")
    elif number == 5:
        book = _book(5, answer, "output/reorder-july.xlsx")
        for sheet in book.worksheets:
            rows = [r for r in range(1, sheet.max_row + 1) if sheet.cell(row=r, column=1).value == "Total"]
            if len(rows) != 1:
                raise NotYet(f"Question 5: the sheet {sheet.title} needs one row with the word Total in column A.")
            row = rows[0]
            last = row - 1
            value = sheet.cell(row=row, column=4).value
            if not str(value).startswith("="):
                raise NotYet(f"Question 5: column D of the Total row on {sheet.title} must be a formula (starting with =), not a number.")
            if _fixed(value) != f"=SUM(D2:D{last})":
                raise NotYet(f"Question 5: on {sheet.title} the formula should add the short_kg numbers above it: =SUM(D2:D{last}). Yours: {value}")
        print("Question 5: Correct. The totals are live formulas.")
    elif number == 7:
        book = _book(7, answer, "output/supplies-to-order.xlsx")
        if "Order" not in book.sheetnames:
            raise NotYet("Question 7: name the sheet Order: to_excel(..., sheet_name=\"Order\", index=False).")
        sheet = book["Order"]
        header = [c.value for c in sheet[1]][:5]
        if header != ["item", "on_hand", "reorder_level", "supplier", "short"]:
            raise NotYet(f"Question 7: the first row must be item, on_hand, reorder_level, supplier, short. Yours: {header}.")
        if not all(c.font.bold for c in sheet[1] if c.value):
            raise NotYet("Question 7: make the header bold: cell.font = Font(bold=True).")
        rows = [r for r in range(2, sheet.max_row + 1) if sheet.cell(row=r, column=1).value]
        if sorted(sheet.cell(row=r, column=1).value for r in rows) != sorted(_low_supplies["item"]):
            raise NotYet("Question 7: the sheet must hold exactly the supplies below their reorder level.")
        for r in rows:
            if _fixed(sheet.cell(row=r, column=5).value) != f"=C{r}-B{r}":
                raise NotYet(f"Question 7: cell E{r} should hold the formula =C{r}-B{r} (reorder level minus on hand). Yours: {sheet.cell(row=r, column=5).value}")
        print("Question 7: Correct. A live formula in every row.")
