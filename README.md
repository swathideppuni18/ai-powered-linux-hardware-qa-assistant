# AI-Powered Linux Hardware Q&A Assistant

## 1. Project Overview

The AI-Powered Linux Hardware Q&A Assistant is a Python-based application that collects system hardware information and answers user questions through an interactive chatbot.

The application uses Linux system commands to detect hardware details such as CPU, RAM, storage, and GPU. It combines Python-based predefined answers with a locally running Large Language Model (LLM) using Ollama.

A Streamlit interface allows users to interact with the assistant easily.

## 2. Objectives

- Collect hardware information from a Linux environment.
- Display CPU, RAM, storage, and GPU details.
- Answer common computer-related questions.
- Integrate a locally running AI model.
- Provide an interactive chatbot interface.
- Demonstrate the integration of Python, Linux commands, and local AI.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Linux / Ubuntu (WSL2) | Hardware information collection |
| Streamlit | Web-based chatbot interface |
| Ollama | Running the local AI model |
| Qwen2.5 0.5B | Local language model |
| JSON | Hardware information representation |
| Linux commands | System information collection |

## 4. Main Features

1. **CPU Information:** Detects processor model, architecture, CPU cores, and logical processors.
2. **RAM Monitoring:** Displays total, used, and available RAM visible to WSL.
3. **Storage Information:** Displays detected disk devices and their capacities.
4. **GPU Detection:** Attempts to identify graphics devices visible to Linux.
5. **Concept-Based Questions:** Provides predefined Python answers about Java, CPU, GPU, RAM, storage, computers, and operating systems.
6. **AI-Based Answers:** Uses Ollama for questions that do not match predefined answers.
7. **Interactive Chatbot:** Provides a Streamlit interface with chat history and a clear-chat option.

## 5. Project Architecture

The application follows this workflow:

1. The user enters a question through the Streamlit interface.
2. The application collects hardware information using `hardware_parser.py`.
3. The `hardware_assistant.py` module processes the question.
4. The application first checks actual hardware information.
5. If the question is not about detected hardware, it checks predefined Python concept answers.
6. If no predefined answer is available, the question is sent to the Ollama local model.
7. The generated answer is displayed in the Streamlit interface.

### Architecture Flow

```text
              User
               |
               v
       Streamlit Interface
               |
               v
       Hardware Assistant
               |
        +------+------+
        |      |      |
        v      v      v
     Hardware Python  Ollama
     Answers  Answers  LLM
        |      |      |
        +------+------+
               |
               v
        Display Answer
               |
               v
              User
```

## 6. Project Folder Structure

```text
hardware-ai-assistant/
│
├── venv/
│
├── hardware_parser.py
│
├── hardware_assistant.py
│
├── app.py
│
└── README.md
```

### File Descriptions

- `hardware_parser.py`: Collects CPU, RAM, storage, and GPU information using Linux commands.
- `hardware_assistant.py`: Handles hardware questions, predefined concept answers, and Ollama integration.
- `app.py`: Provides the Streamlit chatbot interface.
- `README.md`: Contains project documentation.
- `venv/`: Python virtual environment.

## 7. Installation and Setup

### Step 1: Install Ubuntu using WSL2

Install Ubuntu and open the Ubuntu terminal.

### Step 2: Navigate to the project

```bash
cd ~/hardware-ai-assistant
```

### Step 3: Activate the virtual environment

```bash
source venv/bin/activate
```

### Step 4: Install Streamlit

```bash
pip install streamlit
```

### Step 5: Install Ollama

Install Ollama using its official installation instructions:

https://ollama.com/download

### Step 6: Download the AI model

```bash
ollama pull qwen2.5:0.5b
```

### Step 7: Run the application

```bash
streamlit run app.py
```

Open the following URL in your browser:

http://localhost:8501

## 8. Testing

The following questions were tested successfully through the Streamlit application.

| Test Question | Expected Result | Status |
|---|---|---|
| What is Java? | Predefined Java explanation | Passed |
| How many CPU cores do I have? | 4 CPU cores | Passed |
| What is the difference between RAM and storage? | Correct concept explanation | Passed |
| How much RAM is available? | Live WSL-visible RAM information | Passed |

Additional testing was performed directly on the predefined Python concept-answer functions.

## 9. Actual System Information

The application was tested in a WSL2 Ubuntu environment.

- Processor: Intel Core i5-8350U
- CPU cores: 4
- Logical processors: 8
- Architecture: x86_64
- RAM visible to WSL: Approximately 3.75 GB

**Note:** Hardware information displayed by this application represents the resources visible to the WSL environment. It may differ from the complete physical Windows system specifications.

## 10. Limitations

- Hardware information depends on the Linux environment and available system commands.
- WSL may not expose all physical hardware details.
- GPU detection may not identify the actual physical GPU.
- The small local language model may occasionally generate inaccurate answers.
- An Ollama service and downloaded model are required for AI-generated answers.

## 11. Future Enhancements

- Improve hardware detection and reporting.
- Add graphical hardware usage charts.
- Support additional Linux distributions.
- Improve AI answer accuracy.
- Add conversation export functionality.
- Include monitoring of hardware usage over time.

## 12. Conclusion

The AI-Powered Linux Hardware Q&A Assistant demonstrates how Python, Linux system commands, Streamlit, and locally hosted language models can be integrated into a single application.

The project collects system hardware information, answers predefined computer-related questions, and uses a local AI model to handle additional questions.

It provides practical experience with Python development, Linux environments, system information processing, local AI integration, and interactive application development.

---

**Project Name:** AI-Powered Linux Hardware Q&A Assistant  
**Programming Language:** Python  
**AI Model:** Qwen2.5 0.5B  
**Interface:** Streamlit  
**Environment:** Ubuntu on WSL2
