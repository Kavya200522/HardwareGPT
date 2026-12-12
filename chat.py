
from ai_assistant import ask_hardware_assistant


def start_chat():
    print("\n===== HardwareGPT – AI Hardware Assistant =====")
    print("Ask me anything about your laptop hardware.")
    print("Type 'exit' to stop.\n")

    conversation_history = []
    last_topic = None

    topics = {
        "RAM": ["ram", "memory"],
        "CPU": ["cpu", "processor", "cores"],
        "Storage": ["storage", "disk", "drive"],
        "Battery": ["battery", "charging", "charge"],
        "GPU": ["gpu", "graphics", "video card"]
    }

    follow_up_words = [
        "available", "currently", "usage",
        "percentage", "how much", "what about",
        "and how", "its status"
    ]

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("\nHardwareGPT: Goodbye!")
            break

        if not question:
            print("HardwareGPT: Please enter a question.\n")
            continue

        question_lower = question.lower()

        # Identify a new hardware topic.
        current_topic = None

        for topic, keywords in topics.items():
            if any(word in question_lower for word in keywords):
                current_topic = topic
                break

        # Use the previous topic for an ambiguous follow-up.
        if current_topic:
            last_topic = current_topic

        elif last_topic and any(
            word in question_lower for word in follow_up_words
        ):
            question = f"Regarding {last_topic}: {question}"

        print("\nHardwareGPT: Thinking...")

        answer = ask_hardware_assistant(
            question,
            conversation_history
        )

        print(f"\nHardwareGPT: {answer}\n")


if __name__ == "__main__":
    start_chat()
