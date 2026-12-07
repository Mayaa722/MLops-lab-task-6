import gradio as gr
import requests
from fastapi import FastAPI

# Local Ollama server endpoint (the "local phone number" from the lab)
LOCAL_OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"

# Chosen coding model, pulled from the Ollama Library:
#   ollama pull codellama:7b-instruct
MODEL_NAME = "codellama:7b-instruct"

# System prompt that specializes the model as a coding assistant
SYSTEM_PROMPT = (
    "You are an expert Python coding assistant. "
    "When asked for code, reply with a complete, correct, well-commented function "
    "inside a Markdown code block, followed by a short example of how to use it."
)


def generate_code(prompt: str, model_name: str):
    if not prompt:
        return "Please enter a prompt."
    try:
        data = {
            "model": model_name,
            "prompt": prompt,
            "system": SYSTEM_PROMPT,
            "stream": False,
            "options": {
                "num_ctx": 4096,
                "num_predict": 1024,
                "temperature": 0.1,
            },
        }  # This constructs the JSON payload
        response = requests.post(LOCAL_OLLAMA_ENDPOINT, json=data, timeout=600)
        response.raise_for_status()
        return response.json().get("response", "No response found.")
    except Exception as e:
        return f"An error occurred: {str(e)}"


model_dropdown = gr.Dropdown(
    choices=[MODEL_NAME],
    value=MODEL_NAME,
    label="Select Model (Local)",
)

gui = gr.Interface(
    fn=generate_code,
    inputs=[
        gr.Textbox(
            lines=3,
            label="Your Prompt",
            placeholder="e.g. Write a Python function that checks if a string is a palindrome.",
        ),
        model_dropdown,
    ],
    outputs=gr.Markdown(label="Generated Code"),
    title="Local AI Coding Assistant",
    description=f"A local coding assistant powered by {MODEL_NAME} running on Ollama. "
    "Describe the function you need and the model will write it.",
    examples=[
        ["Write a Python function that checks if a string is a palindrome.", MODEL_NAME],
        ["Write a Python function that returns the n-th Fibonacci number.", MODEL_NAME],
    ],
    allow_flagging="never",
)

app = FastAPI(title="Local AI Coding Assistant API")
app = gr.mount_gradio_app(app, gui, path="/")

# Run with: uvicorn app.main:app --reload
