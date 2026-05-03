from datetime import datetime
import random
import time

error_count = 0

def error_counter(msg):
    global error_count
    error_count += 1

    with open("error_log.txt", "a") as f:
        f.write(f"{datetime.now()} | Error {error_count}: {msg}\n")

# Fake error generator
def generate_fake_error():
    fake_errors = [
        "Connection timeout",
        "Database not reachable",
        "Invalid input format",
        "File not found",
        "Permission denied",
        "API failure",
        "Memory overflow"
    ]
    return random.choice(fake_errors)

# Main run
for _ in range(10):   # run 10 times
    error_msg = generate_fake_error()
    error_counter(error_msg)
    print(f"Logged: {error_msg}")

    time.sleep(1)  # prevents CPU overuse