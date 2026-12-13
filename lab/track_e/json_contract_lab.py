import json
cases = [
    {"value": None},
    {"value": (1, 2)},
    {1: "integer key"},
    {"value": {1, 2}},
    {"value": float("nan")},
]
for case in cases:
    try:
        text = json.dumps(case, allow_nan=False)
        restored = json.loads(text)
        print(case, text, restored, case == restored)
    except (TypeError, ValueError) as error:
        print(type(error).__name__, error)