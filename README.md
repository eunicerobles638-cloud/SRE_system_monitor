# Linux Resource Auditor 🖥️

A Python tool I built to monitor system health — checks disk, RAM, and CPU usage, and sends an alert if any of them gets critically high.

I built this as part of my DevOps journey to practice real-time system resource monitoring, similar to basic health checks used in server/infrastructure management.

### What it checks:
* **Disk Usage:** Uses Python's `shutil` module to check how much storage is used.
* **RAM Usage:** Uses `psutil` to check current memory usage.
* **CPU Usage:** Uses `psutil` to check current CPU load.
* **Alerts:** Sends a system notification if disk or RAM usage goes above 90%.

### Features:
* **Modular Design:** Logic is split into separate functions (`check_disk_usage`, `check_ram_usage`, `check_cpu_usage`) for better readability and testability.
* **Safe Alerts:** Notification sending is wrapped in error handling, so the script won't crash if the notification tool isn't available.
* **Unit Tested:** Core logic is covered by automated tests using pytest.
* **Containerized:** Includes a Dockerfile (with `psutil` preinstalled) so the tool runs the same way on any machine.
* **CI/CD Pipeline:** GitHub Actions workflow runs the tests and builds and runs the Docker image on every push to main.

### How to run it:
1. Clone the repo: git clone https://github.com/rbleseunice/linux-resource-auditor.git
2. Go to the folder: cd linux-resource-auditor
3. Install dependencies: pip install psutil
4. Run it: python3 monitor.py

### Running with Docker:
```bash
docker build -t linux-resource-auditor .
docker run --rm linux-resource-auditor
```

Note: inside a container, the reported disk, RAM, and CPU reflect the container's own environment, not necessarily the host machine's. Desktop notifications are not available inside a container, so alerts are skipped there.

### Running tests:
```bash
pip install pytest
python3 -m pytest test_monitor.py -v
```

### Why this matters:
Monitoring disk, memory, and CPU usage is a core part of keeping systems healthy — catching resource issues early prevents downtime. This script automates that check, similar to basic monitoring scripts used in real DevOps/SRE workflows.

### Sample Output:
```
--- SYSTEM REPORT ---
Disk Usage: 45.20%
RAM Usage: 62.30%
CPU Usage: 15.00%
Status: HEALTHY ✅
```
