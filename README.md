# OpenRouter CLI Agent

A clean, beginner-friendly Python CLI application that allows users to ask questions and receive answers from an AI model via the OpenRouter API. Built with simplicity in mind!

## 🚀 Features
- **Direct Terminal Interface:** Ask questions right from your command line.
- **Powered by OpenRouter:** Uses the `google/gemma-3-12b-it:free` model (or any other model you configure).
- **Graceful Error Handling:** Provides helpful messages if the API key is missing, or if the API limits are hit.

## 🛠️ Setup Instructions

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/Divyabansal20/llm-agent-.git
   cd llm-agent-
   ```

2. **Install dependencies:**
   Make sure you have Python installed, then install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. **API Key Configuration:**
   - Create a copy of the `.env.example` file and name it `.env`
   - Grab a free API key from [OpenRouter](https://openrouter.ai/)
   - Paste your key inside the `.env` file replacing `your_api_key_here`

## 🏃 How to Run

Running the script is extremely simple. Just open your terminal in the project directory and execute:

```bash
python app.py
```

You will immediately be greeted by a prompt. Type your question, hit enter, and wait for the AI's response! Press `Ctrl+C` whenever you want to exit.

## 💡 Example

```text
Welcome to the AI Question CLI!
Type your question below (or press Ctrl+C to exit):

Your question: What is the capital of France?

Sending request to OpenRouter API...

--- Response ---
The capital of France is Paris.
----------------
```
