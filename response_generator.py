
def generate_response(question, data):
    """Convert collected hardware data into a simple answer."""

    if not isinstance(data, dict):
        return "Hardware information is unavailable."

    if "error" in data:
        return "I couldn't retrieve that hardware information right now."

    if "message" in data:
        return data["message"]

    question = question.lower()

    # RAM information
    if "ram" in question or "memory" in question:
        total = data.get("total_ram_gb")
        available = data.get("available_ram_gb")
        usage = data.get("ram_usage_percent")

        if total is not None and available is not None:
            answer = (
                f"Your laptop has {total} GB of total RAM. "
                f"{available} GB is currently available."
            )
            if usage is not None:
                answer += f" RAM usage is {usage}%."
            return answer

    # CPU information
    if any(word in question for word in ["cpu", "processor", "cores"]):
        physical = data.get("physical_cores")
        logical = data.get("logical_cores")
        frequency = data.get("cpu_frequency_mhz")

        if physical is not None and logical is not None:
            answer = (
                f"Your laptop has {physical} physical CPU cores "
                f"and {logical} logical cores."
            )
            if frequency is not None:
                answer += f" Current CPU frequency is approximately {frequency:.0f} MHz."
            return answer

    # Storage information
    if any(word in question for word in ["storage", "disk", "space", "drive"]):
        total = data.get("total_storage_gb")
        used = data.get("used_storage_gb")
        free = data.get("free_storage_gb")

        if total is not None and used is not None and free is not None:
            return (
                f"Your laptop has {total} GB of total storage. "
                f"{used} GB is used and {free} GB is free."
            )

    # Battery information
    if any(word in question for word in ["battery", "charging", "charge"]):
        percentage = data.get("battery_percent")
        if percentage is not None:
            plugged_in = data.get("plugged_in")
            status = (
                "plugged in" if plugged_in is True
                else "not plugged in" if plugged_in is False
                else "connection status unavailable"
            )
            return f"Your battery is at {percentage}% and your laptop is {status}."

        return data.get("status", "Battery information is unavailable.")

    # GPU information
    if any(word in question for word in ["gpu", "graphics", "video card"]):
        gpu_names = data.get("gpu_names")

        if gpu_names:
            return "Your laptop has the following graphics hardware: " + ", ".join(gpu_names)

        return data.get("status", "GPU information is unavailable.")

    return "I collected the information, but cannot format this answer yet."
