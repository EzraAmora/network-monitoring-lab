import subprocess
from datetime import datetime

target = "192.168.10.3"

result = subprocess.run(
	["ping", "-c", "4", target],
	capture_output=True,
	text=True
)

if result.returncode == 0:
	status = "ONLINE"
else:
	status = "UNREACHABLE"

timestamp = datetime.now()

print(f"{timestamp} | {target} | {status}")

with open("monitor.log", "a") as log:
	log.write(f"{timestamp} | {target} | {status}\n")

