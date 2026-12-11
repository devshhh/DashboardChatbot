import streamlit as st
#from chatbot import ExcelChatbot

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Knowledge Assistant",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* ---------- MAIN APP ---------- */

.stApp {
    background-color: #F5F7F9;
}

.main .block-container {
    max-width: 100%;
    padding-top: 0.75rem;
    padding-left: 1.2rem;
    padding-right: 1.2rem;
    padding-bottom: 1rem;
}

/* ---------- HEADER ---------- */

.header-container {
    background: white;
    border-radius: 12px;
    padding: 18px 22px;
    margin-bottom: 15px;
    border-left: 5px solid #3DCD58;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.07);
}

.header-title {
    font-size: 26px;
    font-weight: 700;
    color: #222222;
}

.header-subtitle {
    font-size: 13px;
    color: #6B7280;
    margin-top: 3px;
}

/* ---------- KPI CARDS ---------- */

.kpi-card {
    background: white;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
    box-shadow: 0px 1px 6px rgba(0,0,0,0.06);
}

.kpi-value {
    font-size: 22px;
    font-weight: 700;
    color: #3DCD58;
}

.kpi-label {
    font-size: 12px;
    color: #6B7280;
}

/* ---------- CHAT ---------- */

[data-testid="stChatMessage"] {
    margin-bottom: 10px;
}

/* Assistant */

[data-testid="stChatMessage"]:has(div[data-testid="chatAvatarIcon-assistant"]) {
    background: white;
    border-radius: 12px;
    padding: 10px;
    border-left: 4px solid #3DCD58;
    box-shadow: 0px 1px 4px rgba(0,0,0,0.05);
}

/* User */

[data-testid="stChatMessage"]:has(div[data-testid="chatAvatarIcon-user"]) {
    background: #EAF9ED;
    border-radius: 12px;
    padding: 10px;
    border-left: 4px solid #3DCD58;
}

/* ---------- BUTTONS ---------- */

.stButton > button {
    width: 100%;
    border-radius: 8px;
    background: #3DCD58;
    color: white;
    border: none;
    font-weight: 600;
}

.stButton > button:hover {
    background: #2DBE4D;
    color: white;
}

/* ---------- CHAT INPUT ---------- */

[data-testid="stChatInput"] {
    background: white;
}

/* ---------- EXPANDER ---------- */

.streamlit-expanderHeader {
    font-weight: 600;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background-color: white;
}

/* ---------- HIDE STREAMLIT ---------- */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD CHATBOT
# =====================================================

bot = ExcelChatbot(
    "data.xlsx"
)

# =====================================================
# SESSION STATE
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="header-container">
    <div class="header-title">
        🟢 Knowledge Assistant
    </div>
    <div class="header-subtitle">
        Ask questions about dashboard data and business insights
    </div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# TOP ACTION BAR
# =====================================================

col1, col2, col3, col4 = st.columns([2, 2, 2, 2])

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">✓</div>
        <div class="kpi-label">Knowledge Base</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{len(bot.questions)}</div>
        <div class="kpi-label">Questions Loaded</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{len(st.session_state.messages)}</div>
        <div class="kpi-label">Messages</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    if st.button("🔄 New Conversation"):
        st.session_state.messages = []
        st.rerun()

st.markdown("")

# =====================================================
# EXAMPLE QUESTIONS
# =====================================================

with st.expander("💡 Example Questions", expanded=False):

    st.markdown("""
    - What is the total sales amount?
    - Which region has the highest sales?
    - Which category has the highest profit?
    - Which product generated the highest sales?
    - Which customer generated the highest profit?
    - What is the average shipping time?
    """)

# =====================================================
# CHAT HISTORY
# =====================================================

for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🟢"

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):
        st.markdown(message["content"])

# =====================================================
# CHAT INPUT
# =====================================================

question = st.chat_input(
    "Ask a business question..."
)

# =====================================================
# PROCESS QUESTION
# =====================================================

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    answer = bot.answer_question(question)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()
