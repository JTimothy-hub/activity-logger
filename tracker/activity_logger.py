import time
import win32gui
import csv
from datetime import datetime

def get_active_window():
    return win32gui.GetWindowText(win32gui.GetForegroundWindow())

filename = "../logs/activity_log.csv"

# Optional: Add headers if file is new
with open(filename, "a", newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    file.seek(0, 2)
    if file.tell() == 0:
        writer.writerow(["Timestamp", "Active Window"])

print("Logging started... Press Ctrl+C to stop.\n")

try:
    while True:
        window = get_active_window()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {window}")

        with open(filename, "a", newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, window])

        time.sleep(5)
except KeyboardInterrupt:
    print("\nLogging stopped.")
