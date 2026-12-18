MS_TO_NS = 1_000_000

objects = {
    "ball_001": {
        "position": 2.5,
        "confidence": 0.95,
        "last_updated_ns": 500_000_000,
    },
    "obstacle_001": {
        "position": 0.8,
        "confidence": 0.60,
        "last_updated_ns": 1_400_000_000,
    },
}

now_ns = 500_000_000
maximum_age_ns = 500_000_000
elapsed_ns = now_ns - objects["ball_001"]["last_updated_ns"]
fresh = 0 <= elapsed_ns <= maximum_age_ns

objects["ball_001"]["position"] = 2.8
objects["ball_001"]["last_updated_ns"] = now_ns

for object_id, estimate in objects.items():
    age_ns = now_ns - estimate["last_updated_ns"]
    age_ms = age_ns / MS_TO_NS
    is_fresh = age_ns <= maximum_age_ns
    confidence = estimate["confidence"]

    print(
        f"{object_id}: age={age_ms:.0f} ms | "
        f"fresh={is_fresh} | "
        f"confidence={confidence:.2f}"
    )

print(f"ball_001: elapsed={elapsed_ns / MS_TO_NS:.0f} ms | fresh={fresh}")