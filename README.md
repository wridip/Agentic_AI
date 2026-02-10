# Chatbot Project

This project is a simple chatbot application built with Python, LangChain, and Streamlit. It uses Ollama to run a local large language model.

## Prerequisites

- Python 3.12.8
- Pip
- Git

## Steps to Run the Project

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    ```

2.  **Navigate to the project directory:**
    ```bash
    cd "Agentic AI/Chatbot"
    ```

3.  **Create a virtual environment:**
    It is recommended to create a virtual environment to manage the project's dependencies.
    ```bash
    python -m venv venv
    ```
    Activate the virtual environment:
    - On Windows:
      ```bash
      venv\Scripts\activate
      ```
    - On macOS and Linux:
      ```bash
      source venv/bin/activate
      ```

4.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Install and set up Ollama:**
    Follow the instructions on the [Ollama website](https://ollama.ai/) to download and install Ollama on your system.

6.  **Pull the `qwen2.5` model:**
    Once Ollama is installed, run the following command to pull the `qwen2.5` model:
    ```bash
    ollama pull qwen2.5
    ```

7.  **Set up the environment variables:**
    Create a `.env` file in the `Chatbot` directory. This file will store your LangChain API key.
    ```
    LANGCHAIN_API_KEY="your-langchain-api-key"
    ```
    Replace `"your-langchain-api-key"` with your actual LangChain API key.

8.  **Run the application:**
    ```bash
    streamlit run app.py
    ```
    This will start the Streamlit server, and you can access the chatbot in your web browser at the provided URL (usually `http://localhost:8501`).
