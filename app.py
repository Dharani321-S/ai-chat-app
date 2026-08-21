"""
AI Chat Application
Day 11-15: LLM APIs & Application Development

Features:
- User input + AI response
- Persistent chat history (system/user/assistant messages)
- Custom system instructions
- Model parameter controls (temperature, max tokens) -> token/cost management
- Robust error handling
- Basic Streamlit UI
"""

import os
import streamlit as st
import anthropic

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(page_title="AI Chat App", page_icon="💬", layout="centered")
st.title("💬 AI Chat Application")
st.caption("Built with Anthropic's Claude API · Day 11–15 Project")

# ---------------------------------------------------------------------------
# Sidebar: authentication + settings
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Settings")

    # API key: prefer environment variable / Streamlit secrets, else ask user.
    # This keeps the key out of source code (best practice for auth/env vars).
    default_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not default_key and "ANTHROPIC_API_KEY" in st.secrets:
        default_key = st.secrets["ANTHROPIC_API_KEY"]

    api_key = st.text_input(
        "Anthropic API Key",
        value=default_key,
        type="password",
        help="Stored only in this session. Get one at console.anthropic.com",
    )

    model = st.selectbox(
        "Model",
        ["claude-sonnet-4-6", "claude-haiku-4-5-20251001"],
        index=0,
    )

    system_prompt = st.text_area(
        "Custom system instructions",
        value="You are a helpful, concise assistant.",
        help="Sets the assistant's role/behavior for the whole conversation.",
    )

    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
    max_tokens = st.slider(
        "Max tokens per response", 100, 2000, 500, 50,
        help="Lower values reduce cost and response length.",
    )

    st.divider()
    if st.button("🗑️ Clear chat history"):
        st.session_state.messages = []
        st.rerun()

# ---------------------------------------------------------------------------
# Session state: chat history
# ---------------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []  # list of {"role": "user"|"assistant", "content": str}

if "total_tokens_used" not in st.session_state:
    st.session_state.total_tokens_used = 0

# ---------------------------------------------------------------------------
# Render existing chat history
# ---------------------------------------------------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------------------------------------------------------------------
# Chat input + API call
# ---------------------------------------------------------------------------
user_input = st.chat_input("Type your message...")

if user_input:
    if not api_key:
        st.error("Please enter your Anthropic API key in the sidebar first.")
        st.stop()

    # Add and show the user's message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call the API with error handling (robust to auth, rate limit, network errors)
    with st.chat_message("assistant"):
        placeholder = st.empty()
        placeholder.markdown("Thinking...")
        try:
            client = anthropic.Anthropic(api_key=api_key)

            response = client.messages.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt,
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
            )

            ai_text = response.content[0].text
            placeholder.markdown(ai_text)

            # Track token usage for basic cost visibility
            usage = response.usage
            st.session_state.total_tokens_used += usage.input_tokens + usage.output_tokens

            st.session_state.messages.append({"role": "assistant", "content": ai_text})

        except anthropic.AuthenticationError:
            placeholder.error("❌ Invalid API key. Please check your key in the sidebar.")
        except anthropic.RateLimitError:
            placeholder.error("⏳ Rate limit reached. Please wait a moment and try again.")
        except anthropic.APIConnectionError:
            placeholder.error("🌐 Network error — could not reach the API. Check your connection.")
        except anthropic.APIStatusError as e:
            placeholder.error(f"⚠️ API error ({e.status_code}): {e.message}")
        except Exception as e:
            placeholder.error(f"Unexpected error: {e}")

# ---------------------------------------------------------------------------
# Footer: basic cost/usage visibility
# ---------------------------------------------------------------------------
st.sidebar.divider()
st.sidebar.metric("Approx. tokens used this session", st.session_state.total_tokens_used)
