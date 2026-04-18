import streamlit as st

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Sidebar ---
with st.sidebar:
    st.title("🤖 Your AI Agent")
    st.markdown("A simple AI assistant interface built with Streamlit.")
    st.markdown("---")
    
    st.subheader("🧠 Agent Settings")
    st.selectbox("Agent type:", ["General Assistant", "Code Helper", "Data Analyst", "Creative Writer"])
    st.slider("Response creativity", 0.0, 1.0, 0.5)
    st.text_area("System prompt (optional):", placeholder="Define your agent's behavior, tone, etc.")
    st.markdown("---")
    st.caption("Built with ❤️ using Streamlit")

# --- Main Chat Area ---
st.title("💬 Chat with Your AI Agent")

# Initialize message storage
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display existing chat messages
for role, message in st.session_state.chat_history:
    if role == "user":
        st.markdown(f"**🧑 You:** {message}")
    else:
        st.markdown(f"**🤖 Agent:** {message}")

# --- Input box ---
user_input = st.text_input("Type your message here...", key="input")

# When user submits a message
if user_input:
    st.session_state.chat_history.append(("user", user_input))
    
    # Placeholder AI response (you’ll replace this later with your backend logic)
    ai_response = f"That's an interesting thought! You said: '{user_input}'."
    st.session_state.chat_history.append(("ai", ai_response))
    
    # Force refresh to clear input and display reply
    st.experimental_rerun()

# --- Optional Styling ---
st.markdown(
    """
    <style>
    footer {visibility: hidden;}
    .stTextInput input {
        border: 1px solid #ccc;
        border-radius: 10px;
        padding: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)