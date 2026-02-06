# Thoughtful AI Customer Support Agent

A simple chatbot that answers questions about Thoughtful AI's products.

## Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com/) installed

## Setup

**1. Install Ollama and download the model:**

```bash
# macOS
brew install ollama

# Then start Ollama and pull the model
ollama pull llama3.2
```

**2. Install Python dependencies:**

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the App

```bash
source venv/bin/activate
python app.py
```

A browser window will open with the chat interface. If not, go to: http://localhost:7860

## Usage

Ask questions about Thoughtful AI's agents:
- "What does EVA do?"
- "Tell me about the claims processing agent"
- "What are the benefits of Thoughtful AI?"
- or just any question that you want!!!

For other questions, the chatbot will use AI to generate a response.
