print("=== PYTHON LOG ANALYZER STARTED ===")

with open("server-health.log", "r") as file:
    lines = file.readlines()

print(f"Total log lines scanned: {len(lines)}")
print("--- Extracted Memory Reports ---")

for line in lines:
    if "Mem:" in line:
        print(line.strip())

print("=== ANALYSIS COMPLETE ===")
