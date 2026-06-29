import platform
import psutil
import shutil

# Get core info
os_name = platform.system()
release = platform.release()
architecture = platform.machine()

# Get memory info
memory = psutil.virtual_memory()
total_mem = round(memory.total / (1024 ** 3), 2)
used_mem = round(memory.used / (1024 ** 3), 2)

# Get CPU usage
cpu_usage = psutil.cpu_percent(interval=1)

# Get disk usage
disk_usage = psutil.disk_usage("/")
diskusage = round(disk_usage.total / (1024 ** 3), 2)

# Get terminal dimensions
columns, rows = shutil.get_terminal_size()

print("-" * columns)
print(f"OS:        {os_name} {release} {architecture}")
print(f"Memory:    {used_mem}GB / {total_mem}GB")
print(f"CPU Load:  {cpu_usage}%")
print(f"Disk Usage: {disk_usage}%")
print("-" * columns)
