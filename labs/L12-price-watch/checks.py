"""The checks of this lab, and the stand-in for the shop's web service.

get_answer(name) gives you a saved answer of the web service (a file in data/api) the way requests.get does:
it has .status_code, .json() and .raise_for_status(), and a slow server raises Timeout.
Each check works out the right answer from the saved files itself, then compares it with yours."""
import json
from pathlib import Path

import pandas as pd


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_API = Path("data/api")


class RequestError(Exception):
    """Anything that goes wrong with a request (the same job as requests.RequestException)."""


class HTTPError(RequestError):
    pass


class Timeout(RequestError):
    pass


class Answer:
    def __init__(self, status_code, body):
        self.status_code = status_code
        self._body = body

    def json(self):
        return self._body

    def raise_for_status(self):
        if self.status_code >= 400:
            raise HTTPError(f"{self.status_code} error")


def get_answer(name):
    path = _API / f"{name}.json"
    if not path.exists():
        raise RequestError(f"no saved answer called {name}")
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    if raw.get("timeout"):
        raise Timeout("the server took too long")
    return Answer(raw["status"], raw["body"])


# ---- what the right answers are, worked out from the files ----
def _page(n):
    with open(_API / f"supplier_prices_page{n}.json", encoding="utf-8") as f:
        return pd.DataFrame(json.load(f)["items"])


_week = pd.concat([_page(1), _page(2)], ignore_index=True)
_week["price"] = pd.to_numeric(_week["price"].str.replace("$", "", regex=False).str.strip(), errors="coerce")
_rates = get_answer("rates").json()["rates"]
_last = pd.read_csv("data/greenbean_prices_last_week.csv")
_before = _last[["bean", "price_per_kg"]].rename(columns={"price_per_kg": "before"})
_merged = _week[["bean", "price"]].merge(_before, on="bean", how="outer", indicator=True)
_both = _merged[_merged["_merge"] == "both"]
_changed = _both[_both["price"] != _both["before"]].dropna().drop(columns="_merge").copy()
_changed["change_pct"] = ((_changed["price"] - _changed["before"]) / _changed["before"] * 100).round(1)
_top = _changed.sort_values("change_pct", ascending=False).iloc[0]
_new = _merged[_merged["_merge"] == "left_only"][["bean", "price"]]
_gone = _merged[_merged["_merge"] == "right_only"][["bean", "before"]]


def _stock(code):
    try:
        r = get_answer("stock_" + code)
        r.raise_for_status()
    except RequestError:
        return None
    return r.json()["on_hand_kg"]


_EXPECT = {
    1: (len(_week), "Open the file of the page with json.load, make a table from data[\"items\"], and stack the two pages with pd.concat([...], ignore_index=True)."),
    2: (int(_week["price"].isna().sum()),
        "Remove the $ and the spaces (str.replace and str.strip), then pd.to_numeric(..., errors=\"coerce\") turns the dash into a missing value. Count them with isna().sum()."),
    3: ([_stock(c) for c in ["G-ETH", "G-KEN", "G-XYZ", "G-SLOW", "G-COL"]],
        "Use try, then get_answer, then r.raise_for_status(), then return r.json()[\"on_hand_kg\"]; except RequestError: return None. Call it for the five codes in order."),
    4: (round(float((_week["price"] * _rates["EUR"]).mean()), 2),
        "price_eur = price * rates[\"rates\"][\"EUR\"] (rates is the JSON of get_answer(\"rates\")). Round only the average, to 2 decimals."),
    5: ({"new": sorted(_new["bean"]), "gone": sorted(_gone["bean"])},
        "An outer merge with indicator=True marks the rows: left_only is only this week (new), right_only is only last week (gone)."),
    6: ([_top["bean"], float(_top["change_pct"])],
        "Keep the rows with _merge == \"both\" and price != before, drop the empty ones with dropna(), add change_pct = (price - before) / before * 100 rounded to 1 decimal, then sort and take the top row."),
}


def _same(number, answer, expected):
    if number == 3:
        return (isinstance(answer, (list, tuple)) and len(answer) == len(expected)
                and all((a is None and e is None) or (a is not None and e is not None and abs(float(a) - e) < 0.001)
                        for a, e in zip(answer, expected)))
    if number == 5:
        return isinstance(answer, dict) and {k: sorted(v) for k, v in answer.items()} == expected
    if number == 6:
        return isinstance(answer, (list, tuple)) and len(answer) == 2 and answer[0] == expected[0] and abs(float(answer[1]) - expected[1]) < 0.06
    if isinstance(expected, float):
        return isinstance(answer, (int, float)) and abs(float(answer) - expected) < 0.02
    return answer == expected


def check(number, answer):
    if number == 7:
        return _check_book(answer)
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if not _same(number, answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")


def _check_book(path):
    if path is None or not Path(str(path)).exists():
        raise NotYet("Question 7: the file output/price-watch.xlsx is not there yet. Write it with pd.ExcelWriter and put the path in answer_7.")
    sheets = pd.read_excel(path, sheet_name=None)
    if set(sheets) != {"changed", "new", "gone"}:
        raise NotYet(f"Question 7: the sheets must be called changed, new and gone. Yours: {list(sheets)}.")
    if "change_pct" not in sheets["changed"].columns or len(sheets["changed"]) != len(_changed):
        raise NotYet(f"Question 7: the sheet changed needs the column change_pct and {len(_changed)} rows (price changes without the sold-out coffee).")
    if sorted(sheets["new"]["bean"]) != sorted(_new["bean"]) or sorted(sheets["gone"]["bean"]) != sorted(_gone["bean"]):
        raise NotYet("Question 7: the sheet new holds the new beans (bean, price) and the sheet gone the gone beans (bean, before).")
    if any(str(c).startswith("Unnamed") for s in sheets.values() for c in s.columns):
        raise NotYet("Question 7: the row numbers were saved too. Use index=False.")
    print("Question 7: Correct. Three sheets, one workbook.")
