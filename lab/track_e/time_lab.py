import time

start = time.monotonic_ns()

time.sleep(0.5)

end = time.monotonic_ns()

elapsed = end - start

print(elapsed)
print(elapsed / 1_000_000)
print(elapsed / 1_000_000_000)