"""The checks of this lab. Each one works out the right answer itself, then compares it with yours."""
import math


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_trip = {"Roastery to Harbour Light": 42, "Harbour Light to Oak and Ember": 118, "Oak and Ember to Maple and Moss": 76}


def _fuel(km, per100=9.5, price=1.62):
    return round(km * per100 / 100 * price, 2)


def _trips(boxes, per_trip=40):
    return math.ceil(boxes / per_trip)


def _per_box(km, boxes):
    return round(_fuel(km) / boxes, 2)


def _fee(km):
    if km <= 50:
        return 5.00
    elif km <= 100:
        return 8.50
    return 12.00


_electric = round(sum(_fuel(km, 24, 0.28) for km in _trip.values()), 2)

# kind, expected or test calls, hint
_EXPECT = {
    1: ("func", [((100,), _fuel(100)), ((42,), _fuel(42)), ((100, 6, 2.0), 12.0), ((100,), 15.39), ((80, 10), _fuel(80, 10))],
        "fuel_cost(km, per100=9.5, price=1.62): litres = km * per100 / 100, then return round(litres * price, 2). Use return, not print."),
    2: ("list", [_fuel(km) for km in _trip.values()],
        "Start with costs = [], loop over trip (the legs) and append fuel_cost(trip[leg]). Keep the order of the legs."),
    3: ("func", [((130,), 4), ((80,), 2), ((81,), 3), ((10, 5), 2), ((40,), 1)],
        "Boxes divided by the boxes per trip, rounded UP: math.ceil(boxes / per_trip), with per_trip=40 as the default. Remember import math."),
    4: ("func", [((100, 20), _per_box(100, 20)), ((42, 10), _per_box(42, 10)), ((118, 50), _per_box(118, 50))],
        "Call your own function: round(fuel_cost(km) / boxes, 2). Return the value."),
    5: ("float", _electric,
        "Loop over trip and add fuel_cost(trip[leg], 24, 0.28) to a total. The two numbers fill per100 and price. Round the total to 2 decimals."),
    6: ("func", [((30,), 5.0), ((50,), 5.0), ((50.5,), 8.5), ((100,), 8.5), ((101,), 12.0), ((250,), 12.0)],
        "Up to 50 km is 5.00, up to 100 km is 8.50, above that 12.00. Use <= so that exactly 50 and exactly 100 stay in the lower band."),
}


def _same(a, b):
    if isinstance(b, (int, float)) and not isinstance(b, bool):
        return isinstance(a, (int, float)) and not isinstance(a, bool) and abs(a - b) < 0.005
    return a == b


def check(number, answer):
    kind, expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if kind == "func":
        if not callable(answer):
            raise NotYet(f"Question {number}: answer_{number} must be the function itself, without brackets. {hint}")
        for args, want in expected:
            try:
                got = answer(*args)
            except Exception as err:
                raise NotYet(f"Question {number}: the function failed for {args} with {type(err).__name__}: {err}. {hint}")
            if not _same(got, want):
                raise NotYet(f"Question {number}: for {args} the function gives {got!r}, not {want!r}. {hint}")
    elif kind == "list":
        if not (isinstance(answer, list) and len(answer) == len(expected) and all(_same(a, b) for a, b in zip(answer, expected))):
            raise NotYet(f"Question {number}: not yet (you have {answer!r}). {hint}")
    else:
        if not _same(answer, expected):
            raise NotYet(f"Question {number}: not yet (you have {answer!r}). {hint}")
    print(f"Question {number}: Correct.")
