import json

payload = {
    "source": "simulator",
    "data": {
        "distance_m": None,
        "position": [2.0, 1.0]
    },
    "timestamp_ns": 1_800_000_000_000_000_000,
    "monotonic_ns": 500_000_000
}

encoded = json.dumps(payload)
decoded = json.loads(encoded)

print(encoded)
print(type(encoded))
print(type(decoded))
print(payload == decoded)
print(payload is decoded)