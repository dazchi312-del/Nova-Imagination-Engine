required_keys = ["source", "data", "timestamp_ns", "monotonic_ns"]
payload = {"source": "sensor", "data": {}, "confidence": 0.92}
missing_keys = []
extra_keys = []
# Write two traditional loops. No comprehensions yet.
# Print missing_keys and extra_keys.
for key in required_keys:
    if key not in payload:
        missing_keys.append(key)

for key in payload:
    if key not in required_keys:
        extra_keys.append(key)

print("Missing keys:", missing_keys)
print("Extra keys:", extra_keys)

required = set(required_keys)
received = set(payload)
print(required - received)
print(received - required)
print(required & received)