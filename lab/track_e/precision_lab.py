timestamp_a = 1_800_000_000_000_000_000
timestamp_b = timestamp_a + 129

print(timestamp_a == timestamp_b)
print(timestamp_b - timestamp_a)

print(float(timestamp_a))
print(float(timestamp_b))

print(float(timestamp_a) == float(timestamp_b))
print(float(timestamp_b) - float(timestamp_a))