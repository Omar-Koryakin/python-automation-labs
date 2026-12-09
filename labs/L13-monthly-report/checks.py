"""The checks of this lab. Each one works out the right answer from the data itself, then compares it with yours,
or opens the workbook you saved with openpyxl and looks inside."""
import shutil
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import load_workbook

import steps


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_MONTH = "2026-08"
_products = pd.read_csv("data/products.csv")
_customers = pd.read_csv("data/customers.csv", parse_dates=["signup_date"])
_targets = pd.read_csv("data/targets_2026.csv")
_df = steps.get_month(_MONTH)
_figures = steps.key_figures(_df, steps.get_month("2026-07"), _customers, _MONTH)
_channels = steps.channel_table(_df, _MONTH, _targets)
_COLUMNS = ["coffee", "on_hand_kg", "reorder_level_kg", "short_kg"]
_STOCK = "data/stock_count_august.xlsx"


def _expected_reorder():
    s = pd.read_excel(_STOCK, sheet_name="Beans", header=2, usecols="A:E").dropna(how="all")
    for c in ("on_hand_kg", "reorder_level_kg"):
        s[c] = s[c].astype(str).str.replace(" kg", "").astype(float)
    low = s[s["on_hand_kg"] < s["reorder_level_kg"]].copy()
    low["short_kg"] = low["reorder_level_kg"] - low["on_hand_kg"]
    return low[_COLUMNS].reset_index(drop=True)


_reorder = _expected_reorder()
_hers = pd.read_excel("data/report_by_hand_2026-08.xlsx", sheet_name="Channels")
_both = _channels.merge(_hers, on="channel", suffixes=("_ours", "_hers"))
_wrong = _both[_both["revenue_ours"].round(2) != _both["revenue_hers"]]["channel"].iloc[0]


def _path(number, answer):
    if answer is None or not Path(str(answer)).exists():
        raise NotYet(f"Question {number}: the workbook is not there yet. Put the path your function returns in answer_{number}.")
    return Path(str(answer))


def check(number, answer):
    if number == 1:
        return _check_reorder(answer)
    if number == 2:
        want = _reorder.sort_values("short_kg", ascending=False)["coffee"].iloc[0]
        if answer is None:
            raise NotYet("Question 2: no answer yet. Sort your reorder table by short_kg, biggest first, and take the first coffee name.")
        if answer != want:
            raise NotYet("Question 2: not yet. The coffee with the biggest short_kg is the furthest below its level: sort_values(\"short_kg\", ascending=False).")
        print("Question 2: Correct.")
    elif number == 3:
        return _check_save(answer)
    elif number == 4:
        return _check_sheets(_path(4, answer))
    elif number == 5:
        return _check_finish(_path(5, answer))
    elif number == 6:
        if answer is None:
            raise NotYet("Question 6: no answer yet. Merge on channel, compare revenue_ours (rounded to 2 decimals) with revenue_hers, and take the channel where they differ.")
        if answer != _wrong:
            raise NotYet("Question 6: not yet. Filter the rows where revenue_ours.round(2) != revenue_hers and read the channel column.")
        print(f"Question 6: Correct. Priya's {_wrong} number has a typing slip; your pipeline's number is the one to trust.")


def _check_reorder(function):
    if not callable(function):
        raise NotYet("Question 1: define def reorder_list(path): and pass its name to the check.")
    out = function(_STOCK)
    if not isinstance(out, pd.DataFrame):
        raise NotYet("Question 1: the function must return the table (a return line at the end).")
    if list(out.columns) != _COLUMNS:
        raise NotYet(f"Question 1: the table must have the columns {_COLUMNS}. Yours: {list(out.columns)}.")
    if len(out) != len(_reorder):
        raise NotYet(f"Question 1: your list has {len(out)} beans and it should have {len(_reorder)}. Drop the blank row, remove \" kg\", astype(float), then keep on_hand_kg < reorder_level_kg.")
    out = out.sort_values("coffee").reset_index(drop=True)
    want = _reorder.sort_values("coffee").reset_index(drop=True)
    if list(out["coffee"]) != list(want["coffee"]):
        raise NotYet("Question 1: the beans in your list are not the beans below their reorder level.")
    for column in _COLUMNS[1:]:
        if (out[column].astype(float) - want[column]).abs().max() > 0.001:
            raise NotYet(f"Question 1: the numbers in {column} are not right. short_kg = reorder_level_kg - on_hand_kg.")
    print("Question 1: Correct.")


def _check_save(function):
    if not callable(function):
        raise NotYet("Question 3: define def save_sheets(month, sheets): and pass its name to the check.")
    tables = {"First": pd.DataFrame({"a": [1, 2]}), "Second": pd.DataFrame({"b": [3]}), "Third": pd.DataFrame({"c": [4, 5, 6]})}
    path = function("check", tables)
    try:
        if path is None or not Path(str(path)).exists():
            raise NotYet("Question 3: the function must write the file and return its path.")
        book = load_workbook(path)
        if book.sheetnames != ["First", "Second", "Third"]:
            raise NotYet(f"Question 3: the sheets must be called like the keys of the dictionary, in order. Yours: {book.sheetnames}.")
        if book["First"]["A1"].value != "a":
            raise NotYet("Question 3: the first row of a sheet must be the column names, without the row numbers: index=False.")
    finally:
        shutil.rmtree(Path("output") / "check", ignore_errors=True)
    print("Question 3: Correct.")


def _check_sheets(path):
    book = load_workbook(path)
    want = ["Summary", "Channels", "Top products", "Reorder"]
    if book.sheetnames != want:
        raise NotYet(f"Question 4: the sheets must come in this order: {want}. Yours: {book.sheetnames}. A dictionary keeps the order you write it in.")
    sheets = pd.read_excel(path, sheet_name=None)
    summary = sheets["Summary"]
    if len(summary) != 5 or abs(float(summary.loc[summary["Figure"] == "Revenue", "Value"].iloc[0]) - float(_figures.loc[0, "Value"])) > 0.01:
        raise NotYet("Question 4: the Summary sheet must hold the five key figures of August (the table figures).")
    chan = sheets["Channels"].set_index("channel")
    for _, row in _channels.iterrows():
        if abs(float(chan.loc[row["channel"], "revenue"]) - float(row["revenue"])) > 0.01:
            raise NotYet("Question 4: the Channels sheet must hold the channel table of August (the table channels).")
    if len(sheets["Reorder"]) != len(_reorder):
        raise NotYet(f"Question 4: the Reorder sheet must hold the {len(_reorder)} beans of your reorder list.")
    if any(str(c).startswith("Unnamed") for s in sheets.values() for c in s.columns):
        raise NotYet("Question 4: the row numbers were saved too. Use index=False in save_sheets.")
    print("Question 4: Correct. One workbook, four sheets, in the right order.")


def _check_finish(path):
    book = load_workbook(path)
    for sheet in book.worksheets:
        for cell in sheet[1]:
            if not cell.font.bold or cell.fill.fill_type != "solid":
                raise NotYet(f"Question 5: the header of the sheet {sheet.title} must be bold with a fill, on every sheet (loop over book.worksheets).")
        width = sheet.column_dimensions["A"].width
        if not width or width < 20:
            raise NotYet(f"Question 5: column A of {sheet.title} is too narrow: sheet.column_dimensions[\"A\"].width = 28")
    if len(book["Summary"]._images) != 1:
        raise NotYet("Question 5: the Summary sheet needs the picture: book[\"Summary\"].add_image(XLImage(picture), \"E2\"), then book.save(path).")
    if book.sheetnames != ["Summary", "Channels", "Top products", "Reorder"]:
        raise NotYet("Question 5: the sheets changed order. Do not rename or move them.")
    print("Question 5: Correct. The workbook looks finished, with its picture.")
