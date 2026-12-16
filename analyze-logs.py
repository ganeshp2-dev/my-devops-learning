print("=== SMART AIOps LOG ANALYZER ===")

with open("server-health.log", "r") as file:
    lines = file.readlines()

for line in lines:
    if "Mem:" in line:
        parts = line.split()
        available_ram = parts[-1]  # शेवटचा आकडा म्हणजे Available RAM (उदा. 5.9Gi)
        ram_value = float(available_ram.replace("Gi", ""))
        
        if ram_value > 2.0:
            print(f"[OK] Healthy Server -> Available RAM: {available_ram}")
        else:
            print(f"[WARNING] Low Memory Alert -> Only {available_ram} left!")

print("=== SCAN COMPLETE ===")
