"""The checks of this lab. Each one works out the right answer itself, then looks at the files you made."""
import csv
from pathlib import Path


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_DATA, _OUT, _FILES = Path("data"), Path("output"), Path("files")
_tasks = [line.strip() for line in (_DATA / "personal" / "todo.txt").read_text().splitlines() if line.strip() != ""]

_totals = {}
with open(_DATA / "shop" / "roast_log.csv", newline="") as _f:
    for _row in csv.DictReader(_f):
        if _row["roasted_kg"] == "":
            continue
        _totals[_row["bean"]] = round(_totals.get(_row["bean"], 0) + float(_row["roasted_kg"]), 2)

_PHOTOS = sorted(["Market 2026-08-03 at 09-15.jpg", "Market 2026-08-03 at 13-44.jpg", "Market 2026-08-04 at 08-22.jpg",
                  "Market 2026-08-04 at 17-19.jpg", "Market 2026-08-05 at 10-00.jpg", "Market 2026-08-05 at 15-33.jpg",
                  "Market 2026-08-06 at 09-20.jpg"])

_KIND_OF = {"beach.jpg": "Images", "cat-on-sofa.jpg": "Images", "logo-idea.png": "Images", "team-photo.Jpg": "Images",
            "invoice-march.pdf": "Documents", "contract-signed.PDF": "Documents", "cover-letter.docx": "Documents",
            "shopping.txt": "Documents", "ideas.txt": "Documents", "budget-2026.csv": "Spreadsheets",
            "sales-export.csv": "Spreadsheets", "stock-sheet.xlsx": "Spreadsheets", "timetable.xlsx": "Spreadsheets",
            "backup-oct.zip": "Archives", "fonts.zip": "Archives", "README": "Other", "notes.md": "Other"}
_moved = {}
for _kind in _KIND_OF.values():
    _moved[_kind] = _moved.get(_kind, 0) + 1


def _fail(number, text):
    raise NotYet(f"Question {number}: not yet. {text}")


def _need_file(number, answer):
    if answer is None:
        _fail(number, "No answer yet. Put the path of the file you wrote in the answer name.")
    path = Path(answer)
    if not path.exists():
        _fail(number, f"I cannot find {path}. Did the cell that writes it run, and does the path point into the output folder?")
    return path


def check(number, answer):
    if number == 1:
        if answer != len(_tasks):
            _fail(1, f"You have {answer!r}. Read the file with splitlines, and count only the lines that are not empty after strip().")
    elif number == 2:
        lines = _need_file(2, answer).read_text().splitlines()
        if lines != _tasks:
            _fail(2, f"The file has {len(lines)} lines, and I expected {len(_tasks)} tasks, one on each line, with no empty "
                     "lines and no stray spaces. Write task + \"\\n\" for every cleaned task, with open(..., \"w\").")
    elif number == 3:
        if not isinstance(answer, dict) or set(answer) != set(_totals) or any(abs(answer[k] - _totals[k]) > 0.01 for k in _totals):
            _fail(3, "Make a dictionary with one key for each bean and the sum of roasted_kg as the value (float(row[\"roasted_kg\"])), "
                     "rounded to 2 decimals. Two roasts have an empty roasted_kg: skip the rows where it is an empty text.")
    elif number == 4:
        path = _need_file(4, answer)
        text = path.read_text().splitlines()
        if any(line.strip() == "" for line in text):
            _fail(4, "The file has empty lines between the rows. Open it with newline=\"\" : open(path, \"w\", newline=\"\").")
        with open(path, newline="") as f:
            rows = list(csv.reader(f))
        if not rows or rows[0] != ["bean", "roasted_kg"]:
            _fail(4, "The first row must be the header: bean, roasted_kg.")
        got = {r[0]: float(r[1]) for r in rows[1:]}
        if set(got) != set(_totals) or any(abs(got[k] - _totals[k]) > 0.01 for k in _totals) or len(rows) - 1 != len(_totals):
            _fail(4, f"I expected one row for each of the {len(_totals)} beans with its total. Write them with writer.writerow([bean, total]).")
    elif number == 5:
        names = sorted(p.name for p in (_FILES / "photos_porto").iterdir())
        if names != _PHOTOS:
            _fail(5, f"The photos in files/photos_porto are named {names[:3]} ... and I expected names like "
                     "'Market 2026-08-03 at 09-15.jpg' (year-month-day, then hour-minute, all with .jpg in small letters). "
                     "Cut the pieces with split(\"_\") and slices, and use photo.rename(...).")
        if sorted(answer or []) != _PHOTOS:
            _fail(5, "The files are right. Put the sorted list of the new names in answer_5.")
    elif number == 6:
        inbox = _FILES / "inbox"
        loose = [p.name for p in inbox.iterdir() if p.is_file()]
        if loose:
            _fail(6, f"These files are still loose in the inbox: {loose[:4]}. Remember .suffix.lower(), so .PDF and .Jpg are found, "
                     "and put every other ending in the folder Other.")
        for name, kind in _KIND_OF.items():
            if not (inbox / kind / name).exists():
                _fail(6, f"{name} should be in the folder {kind}. Check your dictionary of endings: .txt goes to Documents, "
                         ".jpg and .png to Images, .csv and .xlsx to Spreadsheets, .zip to Archives, everything else to Other.")
        if answer != _moved:
            _fail(6, f"The files are in the right folders. Now the dictionary: I expected {_moved}, and you have {answer!r}. "
                     "Count one for each file you moved, with moved[kind] = moved.get(kind, 0) + 1.")
    elif number == 7:
        lines = _need_file(7, answer).read_text().splitlines()
        want = [f"{kind}: {_moved[kind]}" for kind in sorted(_moved)]
        if lines != want:
            _fail(7, f"I expected these lines, one for each folder in alphabetical order: {want}. You have {lines}.")
    print(f"Question {number}: Correct.")
