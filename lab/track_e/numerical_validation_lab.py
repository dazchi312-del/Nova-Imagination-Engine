import math

values = [
    2,
    2.5,
    True,
    False,
    "2.5",
    None,
    float("nan"),
    float("inf"),
]

def enforce_position(value):
    if type(value) not in (int, float):
        raise TypeError(f"Invalid position type: {value}")

    if not math.isfinite(value):
        raise ValueError(f"Invalid position: {value}")

def validate_position(value):
    try:
        enforce_position(value)
        return True
    except (TypeError, ValueError):
        return False

for value in values:
    try:
        enforce_position(value)
        print(repr(value), "Accepted")
    except (TypeError, ValueError) as error:
        print(repr(value), type(error).__name__)