import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Skilled Bridge AI",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Import fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── CSS variables ── */
:root {
    --bg:        #0a0a0f;
    --surface:   #13131a;
    --border:    #1e1e2e;
    --accent:    #7b5ea7;
    --accent2:   #e8c547;
    --text:      #e8e6f0;
    --muted:     #6b6880;
    --user-bg:   #1a1a2e;
    --bot-bg:    #13131a;
    --radius:    14px;
    --font-head: 'Syne', sans-serif;
    --font-body: 'DM Sans', sans-serif;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: var(--font-body) !important;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding: 0 !important;
    max-width: 760px !important;
    margin: 0 auto !important;
}

/* ── App shell ── */
.app-shell {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    background: var(--bg);
}

/* ── Header ── */
.app-header {
    position: sticky;
    top: 0;
    z-index: 100;
    background: rgba(10,10,15,0.85);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-bottom: 1px solid var(--border);
    padding: 16px 24px;
    display: flex;
    align-items: center;
    gap: 14px;
}

.header-logo {
    width: 38px;
    height: 38px;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    flex-shrink: 0;
    box-shadow: 0 0 20px rgba(123,94,167,0.4);
}

.header-title {
    font-family: var(--font-head) !important;
    font-size: 1.15rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--text);
    line-height: 1;
}

.header-sub {
    font-size: 0.72rem;
    color: var(--muted);
    margin-top: 3px;
    letter-spacing: 0.04em;
    font-weight: 300;
}

.status-pill {
    margin-left: auto;
    display: flex;
    align-items: center;
    gap: 6px;
    background: rgba(123,94,167,0.12);
    border: 1px solid rgba(123,94,167,0.25);
    border-radius: 20px;
    padding: 5px 12px;
    font-size: 0.7rem;
    color: var(--accent);
    font-weight: 500;
    letter-spacing: 0.05em;
}

.status-dot {
    width: 6px;
    height: 6px;
    background: #4ade80;
    border-radius: 50%;
    animation: pulse 2s infinite;
    box-shadow: 0 0 6px #4ade80;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}

/* ── Chat messages ── */
.chat-wrap {
    padding: 24px 20px 140px;
    display: flex;
    flex-direction: column;
    gap: 18px;
}

.msg-row {
    display: flex;
    gap: 12px;
    align-items: flex-start;
    animation: fadeUp 0.3s ease forwards;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}

.msg-row.user { flex-direction: row-reverse; }

.avatar {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 15px;
    flex-shrink: 0;
    font-family: var(--font-head);
    font-weight: 700;
}

.avatar.bot {
    background: linear-gradient(135deg, var(--accent), #5c4a8a);
    box-shadow: 0 0 14px rgba(123,94,167,0.35);
}

.avatar.user {
    background: linear-gradient(135deg, #2a2a3e, #1e1e30);
    border: 1px solid var(--border);
    color: var(--accent2);
}

.bubble {
    max-width: 82%;
    padding: 13px 16px;
    border-radius: var(--radius);
    font-size: 0.92rem;
    line-height: 1.65;
    font-weight: 300;
    word-break: break-word;
}

.bubble.bot {
    background: var(--bot-bg);
    border: 1px solid var(--border);
    border-top-left-radius: 4px;
    color: var(--text);
}

.bubble.user {
    background: var(--user-bg);
    border: 1px solid rgba(123,94,167,0.2);
    border-top-right-radius: 4px;
    color: var(--text);
}

.msg-meta {
    font-size: 0.65rem;
    color: var(--muted);
    margin-top: 5px;
    letter-spacing: 0.03em;
}
.msg-row.user .msg-meta { text-align: right; }

/* ── Welcome card ── */
.welcome-card {
    text-align: center;
    padding: 52px 28px 32px;
}

.welcome-glyph {
    font-size: 3rem;
    margin-bottom: 16px;
    filter: drop-shadow(0 0 20px rgba(123,94,167,0.6));
}

.welcome-title {
    font-family: var(--font-head) !important;
    font-size: 1.7rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    background: linear-gradient(135deg, var(--text), var(--accent));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 10px;
}

.welcome-desc {
    font-size: 0.88rem;
    color: var(--muted);
    max-width: 380px;
    margin: 0 auto 28px;
    line-height: 1.6;
    font-weight: 300;
}

.suggestion-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    max-width: 420px;
    margin: 0 auto;
}

.suggestion-btn {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 12px 14px;
    font-size: 0.8rem;
    color: var(--text);
    cursor: pointer;
    text-align: left;
    transition: all 0.2s;
    font-family: var(--font-body);
    line-height: 1.4;
}

.suggestion-btn:hover {
    border-color: var(--accent);
    background: rgba(123,94,167,0.08);
}

/* ── Input area ── */
.input-bar {
    position: fixed;
    bottom: 0;
    left: 50%;
    transform: translateX(-50%);
    width: 100%;
    max-width: 760px;
    background: rgba(10,10,15,0.9);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-top: 1px solid var(--border);
    padding: 14px 16px 20px;
    z-index: 200;
}

/* Override Streamlit text_area */
.stTextArea textarea {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
    font-family: var(--font-body) !important;
    font-size: 0.92rem !important;
    padding: 12px 16px !important;
    resize: none !important;
    line-height: 1.5 !important;
    transition: border-color 0.2s !important;
}

.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(123,94,167,0.12) !important;
    outline: none !important;
}

.stTextArea textarea::placeholder { color: var(--muted) !important; }

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--accent), #5c4a8a) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: var(--font-head) !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.03em !important;
    padding: 10px 22px !important;
    transition: opacity 0.2s, transform 0.15s !important;
    box-shadow: 0 4px 14px rgba(123,94,167,0.35) !important;
    width: 100% !important;
}

.stButton > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active { transform: translateY(0) !important; }

/* Clear button style */
div[data-testid="column"]:last-child .stButton > button {
    background: transparent !important;
    border: 1px solid var(--border) !important;
    color: var(--muted) !important;
    box-shadow: none !important;
}

div[data-testid="column"]:last-child .stButton > button:hover {
    border-color: #e05555 !important;
    color: #e05555 !important;
}

/* Divider */
hr { border-color: var(--border) !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 4px; }

/* ── Mobile tweaks ── */
@media (max-width: 600px) {
    .chat-wrap { padding: 16px 12px 160px; gap: 14px; }
    .bubble { max-width: 90%; font-size: 0.88rem; }
    .welcome-title { font-size: 1.35rem; }
    .suggestion-grid { grid-template-columns: 1fr; }
    .app-header { padding: 12px 16px; }
    .header-title { font-size: 1rem; }
    .input-bar { padding: 12px 12px 18px; }
}
</style>
""", unsafe_allow_html=True)

# ── Groq client ────────────────────────────────────────────────────────────────
@st.cache_resource
def get_client():
    return Groq(api_key=os.getenv("API_KEY"))

client = get_client()

# ── Session state ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = ""

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
    <div class="header-logo">✦</div>
    <div>
        <div class="header-title">Skilled Bridge AI</div>
        <div class="header-sub">Powered by Llama 3.1 · Groq</div>
    </div>
    <div class="status-pill">
        <div class="status-dot"></div>
        LIVE
    </div>
</div>
""", unsafe_allow_html=True)

# ── Message renderer ───────────────────────────────────────────────────────────
def render_messages():
    if not st.session_state.messages:
        # Show welcome screen
        st.markdown("""
        <div class="welcome-card">
            <div class="welcome-glyph">✦</div>
            <div class="welcome-title">Skilled Bridge AI</div>
            <div class="welcome-desc">
                Your intelligent assistant, ready to help with anything —
                research, writing, code, analysis, and more.
            </div>
            <div class="suggestion-grid">
                <button class="suggestion-btn" onclick="window.parent.document.querySelector('textarea').value='Explain quantum computing in simple terms'; window.parent.document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}))">
                    🔬 Explain quantum computing simply
                </button>
                <button class="suggestion-btn" onclick="window.parent.document.querySelector('textarea').value='Write a Python function to sort a list'; window.parent.document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}))">
                    💻 Write a Python sort function
                </button>
                <button class="suggestion-btn" onclick="window.parent.document.querySelector('textarea').value='Give me 5 productivity tips for remote work'; window.parent.document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}))">
                    🚀 Remote work productivity tips
                </button>
                <button class="suggestion-btn" onclick="window.parent.document.querySelector('textarea').value='Summarize the key ideas of Stoicism'; window.parent.document.querySelector('textarea').dispatchEvent(new Event('input', {bubbles:true}))">
                    📚 Key ideas of Stoicism
                </button>
            </div>
        </div>
        """, unsafe_allow_html=True)
        return

    st.markdown('<div class="chat-wrap">', unsafe_allow_html=True)
    import html as html_lib
    for msg in st.session_state.messages:
        role = msg["role"]
        content = html_lib.escape(msg["content"]).replace("\n", "<br>")
        if role == "user":
            st.markdown(f"""
            <div class="msg-row user">
                <div>
                    <div class="bubble user">{content}</div>
                    <div class="msg-meta">You</div>
                </div>
                <div class="avatar user">U</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="msg-row bot">
                <div class="avatar bot">✦</div>
                <div>
                    <div class="bubble bot">{content}</div>
                    <div class="msg-meta">Skilled Bridge AI</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

render_messages()

# ── Input section (fixed bottom bar via st components) ─────────────────────────
st.markdown('<div class="input-bar">', unsafe_allow_html=True)

user_input = st.text_area(
    label="",
    placeholder="Ask anything… (Shift+Enter for new line)",
    key="chat_input",
    height=60,
    label_visibility="collapsed",
)

col1, col2 = st.columns([4, 1])
with col1:
    send = st.button("Send  ➤", key="send_btn", use_container_width=True)
with col2:
    clear = st.button("Clear", key="clear_btn", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── Handle clear ───────────────────────────────────────────────────────────────
if clear:
    st.session_state.messages = []
    st.rerun()

# ── Handle send ────────────────────────────────────────────────────────────────
if send and user_input.strip():
    prompt = user_input.strip()
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Build API message list
    api_messages = [{"role": "system", "content": "You are a helpful, knowledgeable assistant. Be concise, clear, and friendly."}]
    for m in st.session_state.messages:
        api_messages.append({"role": m["role"], "content": m["content"]})

    # Stream response
    with st.spinner(""):
        stream = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=api_messages,
            stream=True,
        )
        response_text = ""
        for chunk in stream:
            delta = chunk.choices[0].delta.content
            if delta:
                response_text += delta

    st.session_state.messages.append({"role": "assistant", "content": response_text})
    st.rerun()
