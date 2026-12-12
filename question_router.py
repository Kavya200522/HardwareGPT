
from tool_registry import execute_tool


def route_question(question):
    """Identify the hardware topic from a user's question."""

    question = question.lower().strip()

    # RAM and memory questions
    if any(word in question for word in [
        "ram", "memory"
    ]):
        return execute_tool("system_information")

    # CPU and processor questions
    elif any(word in question for word in [
        "cpu", "processor", "cores"
    ]):
        return execute_tool("cpu_information")

    # Storage questions
    elif any(word in question for word in [
        "storage", "disk", "space", "drive"
    ]):
        return execute_tool("disk_information")

    # Battery questions
    elif any(word in question for word in [
        "battery", "charging", "charge"
    ]):
        return execute_tool("battery_information")
        # GPU information
    elif any(word in question for word in [
        "gpu", "graphics", "graphics card", "video card"
    ]):
        return execute_tool("gpu_information")

    else:
        return {
            "message": "I couldn't identify the hardware information requested. Could you rephrase your question?"
        }


if __name__ == "__main__":
    while True:
        question = input("\nAsk about your hardware (type exit to stop): ")

        if question.lower().strip() == "exit":
            print("Goodbye!")
            break

        result = route_question(question)

        print("\nHardwareGPT:")
        print(result)
