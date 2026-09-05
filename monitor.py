import shutil
import psutil
import os

def check_disk_usage():
    total, used, free = shutil.disk_usage("/")
    return (used / total) * 100

def check_ram_usage():
    return psutil.virtual_memory().percent

def check_cpu_usage():
    try:
        return psutil.cpu_percent(interval = 1)
    except PermissionError:
        return 0.0

def send_alert(disk_percent, ram_percent):
    try:
        os.system(
            'termux-notification --title "SRE ALERT" '
            '--content "Disk: {:.2f}% RAM: {:.2f}%" --priority high'.format(
                disk_percent, ram_percent
            )
        )
    except Exception:
        print("[!] Could not send notification.")

def main():
    disk_percent = check_disk_usage()
    ram_percent = check_ram_usage()
    cpu_percent = check_cpu_usage()

    print("---SYSTEM REPORT---")
    print(f"Disk Usage: {disk_percent:.2f}%")
    print(f"RAM Usage: {ram_percent:.2f}%")
    print(f"CPU Usage: {cpu_percent:.2f}%")

    if disk_percent > 90:
       print("⚠️  ALERT: Disk usage is critically high!")

    if ram_percent > 90:
       print("⚠️  ALERT: RAM usage is critically high!")

    if disk_percent > 90 or ram_percent > 90:
       send_alert(disk_percent, ram_percent)
    else:
        print("Status: is HEALTHY ✅")

if __name__ == "__main__":
    main()
