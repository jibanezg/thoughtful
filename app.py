"""
Thoughtful AI Customer Support Agent

A simple conversational AI agent that answers questions about Thoughtful AI's products.
Uses predefined responses for known questions and falls back to LLM for other queries.
"""

import json
import gradio as gr
import ollama
from vector_store import KnowledgeBase

def _load_pre_defined_data() -> dict:
    try:
        with open("pre_defined_data.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError("Pre-defined data file not found")
    except json.JSONDecodeError:
        raise json.JSONDecodeError("Invalid JSON format in pre-defined data file")

def _load_knowledge_base() -> KnowledgeBase:
    data = _load_pre_defined_data()
    knowledge_base = KnowledgeBase([(q["question"], q["answer"]) for q in data["questions"]], query_threshold=0.3)
    knowledge_base.initialize_vector_store()
    return knowledge_base

def get_llm_response(message: str) -> str:
    return ollama.chat(model="llama3.2", messages=[{"role": "user", "content": message}])["message"]["content"]

def main():
    knowledge_base = _load_knowledge_base()
    def get_response(message, history=None):    
        responses = knowledge_base.search_vector_store(message)
        if responses:
            return responses[0][1]
        else:
            return get_llm_response(message)

    UI = gr.ChatInterface(fn=get_response, title="Thoughtful AI Customer Support Agent", description="Ask me anything about Thoughtful AI's products and services.")
    UI.launch()

if __name__ == "__main__":
    main()
