
import platform
import psutil


def get_system_information():
    """Collect basic system information without modifying the computer."""

    memory = psutil.virtual_memory()

    return {
        "operating_system": platform.system(),
        "os_version": platform.version(),
        "processor": platform.processor(),
        "architecture": platform.machine(),
        "total_ram_gb": round(memory.total / (1024 ** 3), 2),
        "available_ram_gb": round(memory.available / (1024 ** 3), 2),
        "ram_usage_percent": memory.percent
    }

import os


def get_cpu_information():
    return {
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True),
        "cpu_frequency_mhz": (
            psutil.cpu_freq().current
            if psutil.cpu_freq() else None
        )
    }


def get_disk_information():
    disk = psutil.disk_usage(os.path.abspath(os.sep))

    return {
        "total_storage_gb": round(disk.total / (1024 ** 3), 2),
        "used_storage_gb": round(disk.used / (1024 ** 3), 2),
        "free_storage_gb": round(disk.free / (1024 ** 3), 2)
    }


def get_battery_information():
    battery = psutil.sensors_battery()

    if battery is None:
        return {"status": "Battery information unavailable"}

    return {
        "battery_percent": battery.percent,
        "plugged_in": battery.power_plugged
    }


def get_gpu_information():
    """Read GPU names using a fixed, read-only Windows query."""

    if platform.system() != "Windows":
        return {
            "error": "GPU detection is not yet configured for this operating system."
        }

    import subprocess

    safe_query = (
        "Get-CimInstance -ClassName Win32_VideoController "
        "| Select-Object -ExpandProperty Name"
    )

    try:
        result = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                safe_query
            ],
            capture_output=True,
            text=True,
            timeout=10,
            check=False
        )

        if result.returncode != 0:
            return {"error": "Unable to detect GPU information."}

        gpu_names = [
            name.strip()
            for name in result.stdout.splitlines()
            if name.strip()
        ]

        if not gpu_names:
            return {"status": "No GPU information was found."}

        return {"gpu_names": gpu_names}

    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        return {"error": "GPU detection is currently unavailable."}


if __name__ == "__main__":
    print("\n===== HARDWARE INFORMATION =====")

    sections = {
        "SYSTEM": get_system_information(),
        "CPU": get_cpu_information(),
        "STORAGE": get_disk_information(),
        "BATTERY": get_battery_information()
    }

    for section, information in sections.items():
        print(f"\n--- {section} ---")

        for key, value in information.items():
            print(f"{key.replace('_', ' ').title()}: {value}")

