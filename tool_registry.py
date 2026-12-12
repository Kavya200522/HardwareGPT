
import platform

if platform.system() == "Linux":
    from hardware_tools_linux import (
        get_system_information,
        get_cpu_information,
        get_memory_information,
        get_disk_information,
        get_battery_information,
        get_gpu_information
    )

    def get_linux_system_information():
        system = get_system_information()
        memory = get_memory_information()
        return {**system, **memory}

    SAFE_TOOLS = {
        "system_information": get_linux_system_information,
        "cpu_information": get_cpu_information,
        "disk_information": get_disk_information,
        "battery_information": get_battery_information,
        "gpu_information": get_gpu_information
    }

elif platform.system() == "Windows":
    from hardware_tools import (
        get_system_information,
        get_cpu_information,
        get_disk_information,
        get_battery_information,
        get_gpu_information
    )

    SAFE_TOOLS = {
        "system_information": get_system_information,
        "cpu_information": get_cpu_information,
        "disk_information": get_disk_information,
        "battery_information": get_battery_information,
        "gpu_information": get_gpu_information
    }

else:
    SAFE_TOOLS = {}


def execute_tool(tool_name):
    """Execute only predefined, approved hardware tools."""

    if tool_name not in SAFE_TOOLS:
        return {"error": "This tool is not allowed or unavailable."}

    try:
        return SAFE_TOOLS[tool_name]()
    except Exception:
        return {
            "error": "Unable to collect this hardware information."
        }
