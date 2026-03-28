import streamlit as st
from query import get_answer

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Enterprise RAG Assistant",
    page_icon="🧠",
    layout="centered",
)

# ── Custom CSS ───────────────────────────────────────────────
st.markdown("""
<style>
    /* Global font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    /* Hide default streamlit branding */
    #MainMenu, footer, header { visibility: hidden; }

    /* Title styling */
    .main-title {
        text-align: center;
        padding: 1.5rem 0 0.5rem;
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .sub-title {
        text-align: center;
        color: #888;
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
    }

    /* Source cards */
    .source-card {
        background: #1e1e2e;
        border: 1px solid #313244;
        border-radius: 10px;
        padding: 0.7rem 1rem;
        margin: 0.3rem 0;
        font-size: 0.85rem;
        color: #cdd6f4;
    }

    /* Confidence bar container */
    .confidence-bar-bg {
        background: #313244;
        border-radius: 8px;
        height: 8px;
        width: 100%;
        margin-top: 0.3rem;
    }
    .confidence-bar-fill {
        height: 8px;
        border-radius: 8px;
        transition: width 0.5s ease;
    }

    /* Chat messages */
    .stChatMessage { border-radius: 12px !important; }
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────
st.markdown('<div class="main-title">🧠 Enterprise RAG Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Ask questions about your company documents</div>', unsafe_allow_html=True)

# ── Session State ────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Render Chat History ──────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🧑‍💼" if msg["role"] == "user" else "🧠"):
        st.markdown(msg["content"])

        # Show sources & confidence for assistant messages
        if msg["role"] == "assistant" and "sources" in msg:
            with st.expander("📄 Sources & Confidence", expanded=False):
                for src in msg["sources"]:
                    st.markdown(
                        f'<div class="source-card">📁 <b>{src["file"]}</b> &nbsp;·&nbsp; Page {src["page"]}</div>',
                        unsafe_allow_html=True,
                    )

                conf = msg.get("confidence", 0)
                conf_pct = round(conf * 100, 2)
                color = "#a6e3a1" if conf >= 0.7 else "#f9e2af" if conf >= 0.4 else "#f38ba8"
                st.markdown(f"**📊 Confidence: {conf_pct}%**")
                st.markdown(
                    f'<div class="confidence-bar-bg">'
                    f'<div class="confidence-bar-fill" style="width:{conf_pct}%; background:{color};"></div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                if conf < 0.4:
                    st.warning("⚠️ Low confidence — answer may not be reliable.")

# ── Chat Input ───────────────────────────────────────────────
if prompt := st.chat_input("💬 Ask a question about your documents..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍💼"):
        st.markdown(prompt)

    # Get answer
    with st.chat_message("assistant", avatar="🧠"):
        with st.spinner("Thinking..."):
            answer, docs, confidence = get_answer(prompt)

        st.markdown(answer)

        # Build sources list
        sources = []
        for doc in docs:
            sources.append({
                "file": doc.metadata.get("source", "Unknown"),
                "page": doc.metadata.get("page", "?"),
            })

        # Show sources
        with st.expander("📄 Sources & Confidence", expanded=True):
            for src in sources:
                st.markdown(
                    f'<div class="source-card">📁 <b>{src["file"]}</b> &nbsp;·&nbsp; Page {src["page"]}</div>',
                    unsafe_allow_html=True,
                )

            conf_pct = round(confidence * 100, 2)
            color = "#a6e3a1" if confidence >= 0.7 else "#f9e2af" if confidence >= 0.4 else "#f38ba8"
            st.markdown(f"**📊 Confidence: {conf_pct}%**")
            st.markdown(
                f'<div class="confidence-bar-bg">'
                f'<div class="confidence-bar-fill" style="width:{conf_pct}%; background:{color};"></div>'
                f'</div>',
                unsafe_allow_html=True,
            )
            if confidence < 0.4:
                st.warning("⚠️ Low confidence — answer may not be reliable.")

    # Save to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources,
        "confidence": confidence,
    })
