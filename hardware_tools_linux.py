
import os
import platform
import shutil
import subprocess


def read_file(path):
    """Safely read a system information file."""

    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except (OSError, PermissionError):
        return None


def get_system_information():
    return {
        "operating_system": platform.system(),
        "os_version": platform.release(),
        "architecture": platform.machine()
    }


def get_cpu_information():
    cpu_info = read_file("/proc/cpuinfo")

    if not cpu_info:
        return {"error": "CPU information is unavailable."}

    model = "Unknown"
    physical_cores = set()

    for line in cpu_info.splitlines():
        if line.startswith("model name"):
            model = line.split(":", 1)[1].strip()

        if line.startswith("core id"):
            physical_cores.add(line.split(":", 1)[1].strip())

    return {
        "processor": model,
        "logical_cores": os.cpu_count(),
        "physical_cores": len(physical_cores) or None
    }


def get_memory_information():
    memory_info = read_file("/proc/meminfo")

    if not memory_info:
        return {"error": "Memory information is unavailable."}

    values = {}

    for line in memory_info.splitlines():
        parts = line.split()

        if len(parts) >= 2:
            values[parts[0].rstrip(":")] = int(parts[1])

    total = values.get("MemTotal")
    available = values.get("MemAvailable")

    if total is None or available is None:
        return {"error": "Unable to calculate memory information."}

    return {
        "total_ram_gb": round(total / 1024 / 1024, 2),
        "available_ram_gb": round(available / 1024 / 1024, 2),
        "ram_usage_percent": round(
            ((total - available) / total) * 100, 1
        )
    }


def get_gpu_information():
    if not shutil.which("lspci"):
        return {
            "status": "GPU detection requires the optional lspci utility."
        }

    try:
        result = subprocess.run(
            ["lspci", "-mm"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False
        )

        if result.returncode != 0:
            return {"error": "Unable to detect GPU information."}

        gpu_names = []

        for line in result.stdout.splitlines():
            if '"VGA compatible controller"' in line or '"3D controller"' in line or '"Display controller"' in line:
                gpu_names.append(line)

        if not gpu_names:
            return {"status": "No GPU information was found."}

        return {"gpu_names": gpu_names}

    except (subprocess.TimeoutExpired, OSError):
        return {"error": "GPU detection is currently unavailable."}

def get_disk_information():
    """Read Linux storage information without modifying disks."""

    try:
        result = subprocess.run(
            ["df", "-B1", "--output=size,used,avail", "/"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False
        )

        if result.returncode != 0:
            return {"error": "Unable to retrieve storage information."}

        lines = result.stdout.strip().splitlines()

        if len(lines) < 2:
            return {"error": "Storage information is unavailable."}

        total, used, free = map(int, lines[1].split())

        gb = 1024 ** 3

        return {
            "total_storage_gb": round(total / gb, 2),
            "used_storage_gb": round(used / gb, 2),
            "free_storage_gb": round(free / gb, 2)
        }

    except (subprocess.TimeoutExpired, OSError, ValueError):
        return {"error": "Unable to retrieve storage information."}


def get_battery_information():
    """Read battery information from Linux system files."""

    battery_path = "/sys/class/power_supply"

    try:
        for device in os.listdir(battery_path):
            device_path = os.path.join(battery_path, device)

            battery_type = read_file(
                os.path.join(device_path, "type")
            )

            if battery_type and battery_type.strip() == "Battery":
                capacity = read_file(
                    os.path.join(device_path, "capacity")
                )
                status = read_file(
                    os.path.join(device_path, "status")
                )

                if capacity is None:
                    continue

                return {
                    "battery_percent": int(capacity.strip()),
                    "status": status.strip() if status else "Unknown"
                }

        return {"status": "No battery detected."}

    except (OSError, ValueError):
        return {"error": "Unable to retrieve battery information."}
