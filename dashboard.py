import os
import shutil
import platform
from datetime import datetime

def uptime():
    with open("/proc/uptime") as f:
        seconds = float(f.read().split()[0])
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    return f"{h} ঘণ্টা {m} মিনিট"

def memory():
    info = {}
    with open("/proc/meminfo") as f:
        for line in f:
            key, value = line.split(":")
            info[key] = int(value.split()[0])
    total = info["MemTotal"] / 1024
    available = info["MemAvailable"] / 1024
    return total - available, total

print("=" * 40)
print("        SYSTEM DASHBOARD")
print("=" * 40)
print("সময়        :", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("সিস্টেম     :", platform.system(), platform.release())
print("আপটাইম      :", uptime())
print(f"লোড (১ মিনিট) : {os.getloadavg()[0]:.2f}")
used, total = memory()
print(f"মেমোরি      : {used:.0f} MB / {total:.0f} MB")
disk = shutil.disk_usage("/")
print(f"ডিস্ক        : {disk.used / 1e9:.1f} GB / {disk.total / 1e9:.1f} GB")
print("=" * 40)