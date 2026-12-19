def is_fresh(last_updated_ns, now_ns, maximum_age_ns):
    """Return True if evidence age is within [0, maximum_age_ns] inclusive."""
    parameters = (
        ("last_updated_ns", last_updated_ns),
        ("now_ns", now_ns),
        ("maximum_age_ns", maximum_age_ns),
    )
    for name, value in parameters:
        if type(value) is not int:
            raise TypeError(f"{name} must be an integer")
        if value < 0:
            raise ValueError(f"{name} must be non-negative")
    age_ns = now_ns - last_updated_ns
    return 0 <= age_ns <= maximum_age_ns

MAXIMUM_AGE_NS = 500_000_000

cases = [
    ("Exactly now", 1_000_000_000, 1_000_000_000, True),
    ("Just inside", 1_000_000_000, 1_499_999_999, True),
    ("Exactly at limit", 1_000_000_000, 1_500_000_000, True),
    ("One ns too old", 1_000_000_000, 1_500_000_001, False ),
    ("Future evidence", 1_000_000_000, 999_999_999, False), 
]

invalid_cases = [
    ("Negative maximum age", 100, 100, -1, ValueError),
    ("Boolean timestamp", True, 100, 500, TypeError),
    ("Negative timestamp", -1, 100, 500, ValueError),
]

for label, last_updated_ns, now_ns, maximum_age_ns, expected_error, in invalid_cases:
    try:
        is_fresh(last_updated_ns, now_ns, maximum_age_ns)
    except expected_error as error:
        print(f"{label}: PASS | {error}")
    else: 
        assert False, f"{label}: expected {expected_error}, but no exception was raised"

for label, last_updated_ns, now_ns, expected in cases:
    actual = is_fresh(last_updated_ns, now_ns, MAXIMUM_AGE_NS)
    age_ns = now_ns - last_updated_ns
    assert actual is expected, f"{label}: expected {expected}, got {actual}, age_ns={age_ns}"
    print(f"{label:<16} age_ns={age_ns:>11_} actual={actual}")