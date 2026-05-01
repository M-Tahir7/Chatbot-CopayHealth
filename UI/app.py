import streamlit as st
import requests

# ========================
# CONFIG
# ========================
API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="CopayHealth Assistant",
    page_icon="💬",
    layout="centered"
)

# ========================
# CUSTOM CSS
# ========================
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&display=swap');

        * {
            font-family: 'DM Sans', sans-serif;
        }

        .stApp {
            background: linear-gradient(135deg, #0a0e1a 0%, #0f1524 50%, #0a0e1a 100%);
            min-height: 100vh;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        .main-title {
            text-align: center;
            font-size: 1.8rem;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 4px;
            letter-spacing: -0.5px;
        }

        .main-subtitle {
            text-align: center;
            font-size: 0.88rem;
            color: #5a6a8a;
            margin-bottom: 32px;
            letter-spacing: 0.3px;
        }

        .divider {
            border: none;
            border-top: 1px solid #1e2640;
            margin: 16px 0 24px 0;
        }

        .user-wrap {
            display: flex;
            justify-content: flex-end;
            margin: 10px 0;
        }

        .user-bubble {
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            color: #ffffff;
            padding: 12px 18px;
            border-radius: 20px 20px 4px 20px;
            max-width: 70%;
            font-size: 0.93rem;
            line-height: 1.6;
            box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3);
            word-wrap: break-word;
        }

        .bot-wrap {
            display: flex;
            justify-content: flex-start;
            margin: 10px 0;
            align-items: flex-start;
            gap: 10px;
        }

        .bot-avatar {
            width: 34px;
            height: 34px;
            background: linear-gradient(135deg, #1e3a5f, #2563eb);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 16px;
            flex-shrink: 0;
            margin-top: 2px;
        }

        .bot-bubble {
            background: #141928;
            color: #e2e8f0;
            padding: 14px 18px;
            border-radius: 4px 20px 20px 20px;
            max-width: 72%;
            font-size: 0.93rem;
            line-height: 1.7;
            border: 1px solid #1e2d4a;
            box-shadow: 0 4px 20px rgba(0,0,0,0.3);
            word-wrap: break-word;
        }

        .bot-bubble ul {
            margin: 8px 0 4px 0;
            padding-left: 20px;
        }

        .bot-bubble li {
            margin: 5px 0;
            color: #cbd5e1;
        }

        .bot-bubble p {
            margin: 4px 0;
        }

        .source-tag {
            font-size: 0.72rem;
            color: #3b5280;
            margin-top: 6px;
            margin-left: 44px;
        }

        .stTextInput > div > div > input {
            background-color: #141928 !important;
            color: #e2e8f0 !important;
            border: 1px solid #1e2d4a !important;
            border-radius: 14px !important;
            padding: 14px 18px !important;
            font-size: 0.93rem !important;
            font-family: 'DM Sans', sans-serif !important;
        }

        .stTextInput > div > div > input:focus {
            border-color: #2563eb !important;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15) !important;
        }

        .stTextInput > div > div > input::placeholder {
            color: #3b4a6b !important;
        }

        .stButton > button {
            background: linear-gradient(135deg, #2563eb, #1d4ed8) !important;
            color: white !important;
            border: none !important;
            border-radius: 14px !important;
            padding: 14px 20px !important;
            font-size: 0.93rem !important;
            font-weight: 600 !important;
            width: 100% !important;
            font-family: 'DM Sans', sans-serif !important;
            box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3) !important;
        }

        .stButton > button:hover {
            box-shadow: 0 6px 20px rgba(37, 99, 235, 0.4) !important;
        }

    </style>
""", unsafe_allow_html=True)

# ========================
# HEADER
# ========================
st.markdown('<div class="main-title">💬 CopayHealth Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="main-subtitle">Powered by RAG · Ask anything about payments</div>', unsafe_allow_html=True)
st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ========================
# SESSION STATE
# ========================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "bot",
            "content": "Hi! 👋 I'm your CopayHealth assistant. I can answer questions about payment plans, installments, contributions, and more. What would you like to know?",
            "sources": []
        }
    ]

if "input_text" not in st.session_state:
    st.session_state.input_text = ""


# ========================
# FORMAT BOT ANSWER
# ========================
def format_answer(text: str) -> str:
    lines = text.strip().split("\n")
    html_lines = []
    in_list = False

    for line in lines:
        line = line.strip()
        if not line:
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            continue

        if line.startswith("•") or line.startswith("-") or line.startswith("*"):
            if not in_list:
                html_lines.append("<ul>")
                in_list = True
            clean = line.lstrip("•-* ").strip()
            html_lines.append(f"<li>{clean}</li>")
        else:
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            clean = line.strip('"').strip("'")
            html_lines.append(f"<p>{clean}</p>")

    if in_list:
        html_lines.append("</ul>")

    formatted = "".join(html_lines)
    formatted = formatted.replace(
        "<p>Is there anything else I can help you with? 😊</p>",
        "<br><p>Is there anything else I can help you with? 😊</p>"
    )
    return formatted



# ========================
# DISPLAY CHAT
# ========================
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f'<div class="user-wrap"><div class="user-bubble">{msg["content"]}</div></div>',
            unsafe_allow_html=True
        )
    else:
        formatted = format_answer(msg["content"])
        st.markdown(
            f'<div class="bot-wrap"><div class="bot-avatar">🤖</div><div class="bot-bubble">{formatted}</div></div>',
            unsafe_allow_html=True
        )
        if msg.get("sources") and msg["sources"] != ["unknown"]:
            sources_text = ", ".join(msg["sources"])
            st.markdown(
                f'<div class="source-tag">📄 {sources_text}</div>',
                unsafe_allow_html=True
            )
# ========================
# INPUT
# ========================
st.markdown("<br><br>", unsafe_allow_html=True)

with st.form(key="chat_form",clear_on_submit=True):
    col1, col2 = st.columns([5, 1])
    with col1:
        user_input = st.text_input(
            label="",
            placeholder="Type your question here...",
            key="input_text",  # ✅ key tied directly to session state
            label_visibility="collapsed"
        )
    with col2:
        send = st.form_submit_button("Send 🚀")

# ========================
# HANDLE SEND
# ========================
if send and st.session_state.input_text.strip():
    query = st.session_state.input_text.strip()  # ✅ read from session state

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.spinner("Thinking..."):
        try:
            response = requests.get(
                f"{API_URL}/ask",
                params={"query": query},
                timeout=60
            )
            if response.status_code == 200:
                data = response.json()
                answer = data.get("answer", "No answer found.")
                sources = data.get("sources", [])
            else:
                answer = "Sorry, something went wrong. Please try again."
                sources = []
        except requests.exceptions.ConnectionError:
            answer = "⚠️ Cannot connect to backend. Make sure FastAPI is running on port 8000."
            sources = []
        except Exception as e:
            answer = f"⚠️ Unexpected error: {str(e)}"
            sources = []

    st.session_state.messages.append({
        "role": "bot",
        "content": answer,
        "sources": sources
    })

    # ✅ This works because key="input_text" links directly to session state
    del st.session_state["input_text"]
    st.rerun()