# Local AI Coding Assistant

A specialized **coding assistant** that runs entirely on the local machine.
It uses **Ollama** to serve an open-source coding model and a **Gradio** interface
(mounted on **FastAPI**) to interact with it.

## Model

| Item | Value |
|------|-------|
| Type | Coding model |
| Source | Ollama Library |
| Model name | `codellama:7b-instruct` |

```bash
ollama pull codellama:7b-instruct
ollama run codellama:7b-instruct   # quick test in the terminal, /bye to exit
```

## Project Structure

```
local-ai-assistant/
├── app/
│   └── main.py          # Gradio + FastAPI app that calls the local Ollama server
├── screenshots/
│   ├── calculator.png       # Calculator function
│   ├── bank_account_1.png   # BankAccount class (part 1)
│   ├── bank_account_2.png   # BankAccount class (part 2 + example)
│   └── empty_prompt.png     # Empty prompt handling
├── requirements.txt
├── .gitignore
└── README.md
```

## Run Locally

1. Make sure the Ollama application is running and the model has been pulled.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```
4. Open http://127.0.0.1:8000, type a prompt such as
   *"Write a Python function that checks if a string is a palindrome."* and click **Submit**.

## How It Works

`app/main.py` sends the prompt to the local Ollama endpoint
`http://localhost:11434/api/generate` with a system prompt that tells the model to act
as a Python coding assistant. The model's answer is shown as Markdown in the Gradio UI.

## Screenshots

**Calculator function**

![Calculator function](screenshots/calculator.png)

**BankAccount class**

![BankAccount class part 1](screenshots/bank_account_1.png)

![BankAccount class part 2](screenshots/bank_account_2.png)

**Empty prompt handling**

![Empty prompt](screenshots/empty_prompt.png)
