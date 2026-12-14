
import json
import subprocess
import urllib.request
import urllib.error
import re

MODEL = "qwen2.5:0.5b"
OLLAMA_URL = "http://localhost:11434/api/generate"


# Convert bytes into GB
def bytes_to_gb(value):
    return round(value / (1024 ** 3), 2)


# Get hardware information from hardware_parser.py
def get_hardware_data():
    try:
        result = subprocess.run(
            ["python", "hardware_parser.py"],
            capture_output=True,
            text=True,
            check=True,
            timeout=20
        )

        return json.loads(result.stdout)

    except Exception as error:
        print("Hardware collection error:", error)
        return {}


# Normalize user questions
def normalize_question(question):
    question = question.lower()
    question = re.sub(r"[^a-z0-9\s]", " ", question)
    question = " ".join(question.split())
    return question


# Give predefined answers for computer concepts
def get_concept_answer(question, hardware=None):

    q = normalize_question(question)

    # 1. CPU cores and logical processors
    if (
        "core" in q and (
            "logical processor" in q
            or "logical processors" in q
            or "thread" in q
            or "threads" in q
        )
        or "physical cores" in q
    ):
        answer = (
            "**CPU Core:** A physical processing unit inside a CPU "
            "that executes instructions.\n\n"
            "**Logical Processor:** An execution thread presented "
            "to the operating system. Technologies such as Intel "
            "Hyper-Threading can allow one physical core to support "
            "multiple logical processors."
        )

        if hardware:
            cpu = hardware.get("cpu", {})
            answer += (
                f"\n\nYour system reports "
                f"{cpu.get('cores', 'Unknown')} CPU cores and "
                f"{cpu.get('threads', 'Unknown')} logical processors."
            )

        return answer

    # 2. RAM and storage
    if "ram" in q and "storage" in q:
        return (
            "**RAM (Random Access Memory):** Temporary, volatile "
            "memory used by programs while they are running. "
            "Its contents are generally lost when power is turned off.\n\n"
            "**Storage:** Non-volatile memory used to save files, "
            "applications, and data for long-term use. Data remains "
            "saved even when the computer is turned off."
        )

    # 3. CPU and GPU
    if "cpu" in q and "gpu" in q:
        return (
            "**CPU (Central Processing Unit):** Handles general "
            "computing tasks and executes program instructions.\n\n"
            "**GPU (Graphics Processing Unit):** Handles graphics "
            "processing and can accelerate parallel computations.\n\n"
            "**Main difference:** CPUs are designed for general-purpose "
            "processing, while GPUs are designed to handle many "
            "parallel operations efficiently."
        )

    # 4. Hardware and software
    if "hardware" in q and "software" in q:
        return (
            "**Hardware:** The physical components of a computer, "
            "such as the CPU, RAM, keyboard, and storage devices.\n\n"
            "**Software:** Programs and instructions that run on "
            "a computer, such as operating systems and applications."
        )

    # 5. Java
    if q in ["what is java", "define java", "explain java"]:
        return (
            "**Java** is a high-level, object-oriented programming "
            "language used to develop different types of applications.\n\n"
            "**Important features:**\n"
            "- Object-oriented programming.\n"
            "- Platform independence through the JVM.\n"
            "- Automatic memory management.\n"
            "- Strong type checking.\n\n"
            "**How Java works:**\n"
            "Java source code is compiled into bytecode by the Java "
            "compiler. The Java Virtual Machine (JVM) executes this "
            "bytecode and may use Just-In-Time (JIT) compilation "
            "to convert frequently executed code into native machine code.\n\n"
            "Java is commonly used for web applications, enterprise "
            "software, and backend development."
        )

    # 6. Computer
    if q in ["what is computer", "what is a computer", "define computer"]:
        return (
            "A computer is an electronic device that accepts data, "
            "processes it according to instructions, stores information, "
            "and produces output.\n\n"
            "**Main components:**\n"
            "- CPU: Processes instructions.\n"
            "- RAM: Holds temporary data.\n"
            "- Storage: Saves data for long-term use.\n"
            "- Input devices: Allow users to enter data.\n"
            "- Output devices: Display or produce results."
        )

    # 7. Operating system
    if q in [
        "what is operating system",
        "what is an operating system",
        "define operating system",
        "explain operating system"
    ]:
        return (
            "An **Operating System (OS)** is system software that "
            "manages computer hardware and software resources.\n\n"
            "**Main responsibilities:**\n"
            "- Managing processes.\n"
            "- Managing memory.\n"
            "- Managing files.\n"
            "- Managing hardware devices.\n"
            "- Providing an interface for users and applications.\n\n"
            "Examples include Windows, Linux, and macOS."
        )

    return None


# Give direct answers using actual hardware information
def get_direct_answer(question, hardware):

    q = normalize_question(question)

    if not hardware:
        return None

    cpu = hardware.get("cpu", {})
    ram = hardware.get("ram", {})
    storage = hardware.get("storage", [])
    gpu = hardware.get("gpu", [])

    # CPU core count
    if (
        "how many" in q and "core" in q
        or q in ["cpu cores", "number of cpu cores"]
    ):
        return f"Your system reports {cpu.get('cores', 'Unknown')} CPU cores."

    # Logical processors
    if (
        "how many" in q and (
            "thread" in q or "logical processor" in q
        )
        or q in ["number of threads", "logical processors"]
    ):
        return (
            f"Your system reports "
            f"{cpu.get('threads', 'Unknown')} logical processors."
        )

    # Processor information
    if any(phrase in q for phrase in [
        "what is my processor",
        "processor name",
        "cpu model",
        "my cpu"
    ]):
        return (
            f"Processor: {cpu.get('processor', 'Unknown')}\n\n"
            f"Architecture: {cpu.get('architecture', 'Unknown')}\n\n"
            f"CPU cores: {cpu.get('cores', 'Unknown')}\n\n"
            f"Logical processors: {cpu.get('threads', 'Unknown')}"
        )

    # RAM information
    if any(phrase in q for phrase in [
        "how much ram",
        "ram available",
        "available ram",
        "memory available",
        "total ram"
    ]):
        if isinstance(ram, dict) and "total_bytes" in ram:
            return (
                f"Total RAM visible to WSL: "
                f"{bytes_to_gb(ram['total_bytes'])} GB\n\n"
                f"Used RAM: {bytes_to_gb(ram['used_bytes'])} GB\n\n"
                f"Available RAM: {bytes_to_gb(ram['available_bytes'])} GB"
            )

        return "RAM information is unavailable."

    # Storage information
    if any(phrase in q for phrase in [
        "show storage",
        "storage devices",
        "disk information",
        "how much storage",
        "show disks"
    ]):
        if isinstance(storage, list) and storage:
            answer = "Storage devices visible to WSL:\n\n"

            for device in storage:
                answer += (
                    f"- {device.get('name', 'Unknown')}: "
                    f"{bytes_to_gb(device.get('size_bytes', 0))} GB\n"
                )

            return answer

        return "Storage information is unavailable."

    # GPU information
    if any(phrase in q for phrase in [
        "what is my gpu",
        "show gpu",
        "gpu information",
        "graphics card"
    ]):
        if gpu:
            return "GPU information:\n\n" + "\n".join(
                f"- {item}" for item in gpu
            )

        return "GPU information is unavailable."

    # Overall hardware summary
    if any(phrase in q for phrase in [
        "show my hardware",
        "hardware summary",
        "my computer specifications",
        "system specifications"
    ]):
        return (
            f"Processor: {cpu.get('processor', 'Unknown')}\n\n"
            f"Architecture: {cpu.get('architecture', 'Unknown')}\n\n"
            f"CPU cores: {cpu.get('cores', 'Unknown')}\n\n"
            f"Logical processors: {cpu.get('threads', 'Unknown')}\n\n"
            f"Total RAM visible to WSL: "
            f"{bytes_to_gb(ram.get('total_bytes', 0))} GB"
        )

    return None


# Ask the local Ollama AI model
def ask_ollama(question, hardware):

    prompt = f"""
You are a helpful computer hardware assistant.

Answer the user's question in simple and clear English.

Use the following hardware information only when relevant:
{json.dumps(hardware, indent=2)}

Important rules:
- Do not invent hardware specifications.
- If exact hardware information is unavailable, say so.
- Explain technical concepts accurately.
- Keep answers concise and easy to understand.

User question: {question}

Answer:
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    try:
        data = json.dumps(payload).encode("utf-8")

        request = urllib.request.Request(
            OLLAMA_URL,
            data=data,
            headers={"Content-Type": "application/json"}
        )

        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result.get("response", "The AI model returned no answer.")

    except urllib.error.URLError:
        return (
            "Unable to connect to Ollama. "
            "Please check whether Ollama is running."
        )

    except Exception as error:
        return f"An error occurred while generating the answer: {error}"


# Terminal chatbot
def main():

    hardware = get_hardware_data()

    print("\nAI-Powered Linux Hardware Q&A Assistant")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye!")
            break

        if not question:
            continue

        answer = get_direct_answer(question, hardware)

        if answer is None:
            answer = get_concept_answer(question, hardware)

        if answer is None:
            answer = ask_ollama(question, hardware)

        print("\nAssistant:", answer, "\n")


if __name__ == "__main__":
    main()
