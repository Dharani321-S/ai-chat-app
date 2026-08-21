# AI Chat Application

A chat application built with Python and the Anthropic API, featuring conversation history, custom system instructions, and a simple web UI.

Built as part of **Day 11–15: LLM APIs & Application Development**.

## Features

- 🔑 Secure API key handling via environment variables / Streamlit secrets (never hardcoded)
- 💬 Persistent chat history within a session (system / user / assistant roles)
- 🎛️ Adjustable model parameters — temperature, max tokens (for cost/output control)
- 📝 Custom system instructions (define the assistant's role/behavior)
- 🛡️ Robust error handling (auth errors, rate limits, network issues)
- 📊 Basic token usage tracking (cost visibility)
- 🖥️ Clean, minimal chat UI (Streamlit)

## How It Works

1. User types a message in the chat input.
2. The full conversation history (system + prior turns) is sent to the Claude API.
3. The model's response is displayed and appended to the session's message history.
4. Token usage is tracked and shown in the sidebar.

## Run Locally

```bash
git clone <your-repo-url>
cd ai-chat-app
pip install -r requirements.txt

# Option A: set the key as an environment variable
export ANTHROPIC_API_KEY="your-api-key-here"

streamlit run app.py
```

Alternatively, paste your API key directly into the sidebar field when the app opens (kept only in that session, never saved).

## Deploy for Free (get a Live Website Link)

**Streamlit Community Cloud** (recommended, free):

1. Push this repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Select your repo, branch `main`, and file `app.py`.
4. Under **Advanced settings → Secrets**, add:
   ```
   ANTHROPIC_API_KEY = "your-api-key-here"
   ```
5. Click **Deploy**. You'll get a live URL like `https://your-app-name.streamlit.app`.

## Project Structure

```
ai-chat-app/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .gitignore
├── .streamlit/
│   └── secrets.toml.example        # Template for API key config (do not commit real secrets)
└── README.md
```

## Concepts Applied

- LLM API authentication via environment variables/secrets
- Managing conversation history with system/user/assistant message roles
- Optimizing model parameters (temperature, max_tokens) for cost and quality
- Structured error handling for production-readiness
- Basic API cost/token usage management

## License

MIT
