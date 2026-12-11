import streamlit as st
from chatbot import ExcelChatbot

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Knowledge Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* -------------------------------------------------
   APPLICATION
--------------------------------------------------*/

.stApp {
    background-color: #F5F7F9;
}

/* Main content width */

.main .block-container {
    max-width: 1100px;
    padding-top: 1rem;
    padding-bottom: 2rem;
}

/* -------------------------------------------------
   HEADER
--------------------------------------------------*/

.header-container {
    background: white;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 25px;
    border-left: 6px solid #3DCD58;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
}

.header-title {
    font-size: 30px;
    font-weight: 700;
    color: #222222;
}

.header-subtitle {
    font-size: 14px;
    color: #6B7280;
    margin-top: 4px;
}

/* -------------------------------------------------
   SIDEBAR
--------------------------------------------------*/

[data-testid="stSidebar"] {
    background-color: white;
}

.sidebar-card {
    background-color: #F7F8F9;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #E5E7EB;
}

.sidebar-title {
    font-weight: 600;
    color: #222222;
}

/* -------------------------------------------------
   CHAT MESSAGES
--------------------------------------------------*/

[data-testid="stChatMessage"] {
    padding-top: 10px;
    padding-bottom: 10px;
}

/* User Bubble */

[data-testid="stChatMessage"]:has(div[data-testid="chatAvatarIcon-user"]) {
    background: #E8F8EC;
    border-radius: 12px;
    border-left: 5px solid #3DCD58;
    padding-left: 15px;
    margin-bottom: 10px;
}

/* Assistant Bubble */

[data-testid="stChatMessage"]:has(div[data-testid="chatAvatarIcon-assistant"]) {
    background: white;
    border-radius: 12px;
    border-left: 5px solid #146EF5;
    padding-left: 15px;
    margin-bottom: 10px;
    box-shadow: 0px 1px 6px rgba(0,0,0,0.05);
}

/* -------------------------------------------------
   INPUT BOX
--------------------------------------------------*/

[data-testid="stChatInput"] {
    background-color: white;
}

/* -------------------------------------------------
   BUTTONS
--------------------------------------------------*/

.stButton > button {
    width: 100%;
    border-radius: 8px;
    background: #3DCD58;
    color: white;
    border: none;
    font-weight: 600;
}

.stButton > button:hover {
    background: #2FB94A;
    color: white;
}

/* -------------------------------------------------
   SCROLLBAR
--------------------------------------------------*/

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #C9D1D9;
    border-radius: 10px;
}

/* -------------------------------------------------
   HIDE STREAMLIT BRANDING
--------------------------------------------------*/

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
# HEADER
# =====================================================

st.markdown("""
<div class="header-container">
    <div class="header-title">
        🟢 Knowledge Assistant
    </div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("## 📋 Information")

    st.success("Knowledge Base Loaded")

    st.markdown("### 💡 Example Questions")

    st.markdown("""
- What is the total sales amount?
- Which region has the highest sales?
- Which category has the highest profit?
- Which customer generated the largest profit?
- Which ship mode generated the highest sales?
- What is the average shipping time?
""")

    st.markdown("---")

    st.markdown("""
<div class="sidebar-card">
<b>About</b><br><br>
This assistant retrieves answers from the Excel Question Bank and returns the closest matching response.
</div>
""", unsafe_allow_html=True)

    st.markdown("")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# =====================================================
# SESSION STATE
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# =====================================================
# CHAT HISTORY
# =====================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# =====================================================
# USER INPUT
# =====================================================

question = st.chat_input(
    "Ask a question about the dataset..."
)

# =====================================================
# PROCESS QUESTION
# =====================================================

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    answer = bot.answer_question(question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()