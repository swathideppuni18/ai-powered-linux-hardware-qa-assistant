


import streamlit as st

from hardware_assistant import (
    get_hardware_data,
    get_direct_answer,
    get_concept_answer,
    ask_ollama
)

st.set_page_config(
    page_title="AI Hardware Assistant",
    page_icon="💻",
    layout="wide"
)

st.title("💻 AI-Powered Linux Hardware Q&A Assistant")
st.write("Ask questions about your computer hardware and general concepts.")

# Load hardware information
if "hardware" not in st.session_state:
    st.session_state.hardware = get_hardware_data()

if "messages" not in st.session_state:
    st.session_state.messages = []

hardware = st.session_state.hardware

if hardware is None:
    st.error("Unable to collect hardware information.")
    st.stop()

# Sidebar
st.sidebar.title("🖥️ Hardware Information")

cpu = hardware.get("cpu", {})
ram = hardware.get("ram", {})
storage = hardware.get("storage", [])
gpu = hardware.get("gpu", [])

st.sidebar.subheader("Processor")
st.sidebar.write(cpu.get("processor", "Unknown"))
st.sidebar.write("Architecture:", cpu.get("architecture", "Unknown"))
st.sidebar.write("CPU Cores:", cpu.get("cores", "Unknown"))
st.sidebar.write("Logical Processors:", cpu.get("threads", "Unknown"))

st.sidebar.divider()

st.sidebar.subheader("RAM")

if isinstance(ram, dict) and "total_bytes" in ram:
    st.sidebar.write(f"Total: {ram['total_bytes'] / (1024 ** 3):.2f} GB")
    st.sidebar.write(f"Used: {ram['used_bytes'] / (1024 ** 3):.2f} GB")
    st.sidebar.write(f"Available: {ram['available_bytes'] / (1024 ** 3):.2f} GB")
else:
    st.sidebar.write("RAM information unavailable.")

st.sidebar.divider()

st.sidebar.subheader("Storage")

if isinstance(storage, list) and storage:
    for device in storage:
        if isinstance(device, dict) and device.get("size_bytes"):
            size = device["size_bytes"] / (1024 ** 3)
            st.sidebar.write(f"{device.get('name', 'Disk')}: {size:.2f} GB")
else:
    st.sidebar.write("Storage information unavailable.")

st.sidebar.divider()

st.sidebar.subheader("GPU")

if isinstance(gpu, list):
    for item in gpu:
        st.sidebar.write(item)
else:
    st.sidebar.write(gpu)

st.sidebar.caption("Hardware values are collected from WSL.")

# Welcome message
if not st.session_state.messages:
    st.info(
        "Welcome! Ask about CPU, RAM, storage, GPU, Java, "
        "computers, or operating systems."
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
question = st.chat_input("Ask your question here...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # First: actual hardware information
                answer = get_direct_answer(question, hardware)

                # Second: predefined Python concept answers
                if answer is None:
                    answer = get_concept_answer(question, hardware)

                # Third: Ollama for other questions
                if answer is None:
                    answer = ask_ollama(question, hardware)

                if not answer:
                    answer = "Sorry, I could not generate an answer."

                st.markdown(answer)

            except Exception as error:
                answer = f"An error occurred: {error}"
                st.error(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Clear chat
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
