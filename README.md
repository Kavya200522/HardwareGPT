# HardwareGPT – AI Hardware Assistant

HardwareGPT is an AI-powered hardware assistant that allows users to ask questions about their laptop in natural language and receive clear answers about hardware information.

## Features

- **RAM Information:** Total RAM, available RAM, and memory usage.
- **CPU Information:** Processor details, physical cores, and logical cores.
- **Storage Information:** Total, used, and available disk space.
- **GPU Information:** Graphics hardware details.
- **Battery Information:** Battery percentage and charging status.
- **Natural Language Interaction:** Ask hardware-related questions in simple English.
- **Follow-up Questions:** Supports conversational hardware queries.

## Technologies Used

- Python
- Streamlit
- psutil
- OpenRouter API
- Linux system information interfaces (`/proc`, `/sys`) and system utilities

## Project Structure

```text
HardwareGPT/
│
├── app.py
├── ai_assistant.py
├── chat.py
├── hardware_tools.py
├── hardware_tools_linux.py
├── question_router.py
├── response_generator.py
├── tool_registry.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file using `.env.example`.
5. Add your OpenRouter API key:

```env
OPENROUTER_API_KEY=your_api_key_here
```

6. Start the application:

```bash
streamlit run app.py
```

## Safety and Privacy

- Hardware information is collected using predefined tools.
- The tool registry allows only approved hardware functions.
- No arbitrary AI-generated shell commands are executed.
- API keys are stored in `.env` and must never be uploaded to GitHub.
- When using the cloud AI service, the hardware information included in requests is sent to OpenRouter for processing.

## Platform Support and Testing

The Windows implementation has been tested.

A Linux-specific hardware collection module is included. Linux execution and compatibility still require validation on a Linux environment.

## Future Improvements

- Complete Linux testing across distributions.
- Improve hardware detection and error handling.
- Add support for more hardware components.
- Improve conversational context and follow-up handling.

## Author

Developed as an AI Engineering assessment project.