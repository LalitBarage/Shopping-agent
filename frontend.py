import streamlit as st
import time
from agent import run_shopping_agent

st.set_page_config(
    page_title="AI Shopping Assistant",
    page_icon="🛍️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Google Sans', 'Open Sans', sans-serif !important;
    }

    .main-title {
        text-align: center;
        font-family: 'Google Sans', 'Open Sans', sans-serif;
        font-weight: 800;
        animation: fadeInDown 1s ease-out;
        background: -webkit-linear-gradient(45deg, #4facfe 0%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        text-align: center;
        opacity: 0.8;
        margin-bottom: 2.5rem;
        font-family: 'Google Sans', 'Open Sans', sans-serif;
        font-weight: 300;
        animation: fadeInUp 1s ease-out;
    }
    
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Make all markdown text within chat properly visible and sleek */
    .stMarkdown, .stMarkdown p {
        font-family: 'Google Sans', 'Open Sans', sans-serif;
        font-size: 1rem;
        line-height: 1.6;
    }
    
    /* Style for chat messages */
    .stChatMessage {
        animation: fadeIn 0.5s ease-out;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: scale(0.98); }
        to { opacity: 1; transform: scale(1); }
    }
    </style>
""", unsafe_allow_html=True)


st.markdown('<h1 class="main-title">🛍️ AI Shopping Assistant</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Tell me what you are looking for, and I will find the best recommendations for you!</p>', unsafe_allow_html=True)


if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"], unsafe_allow_html=True)

# React to user input
if prompt := st.chat_input("E.g., I need a high-performance laptop for gaming under $1500"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt, unsafe_allow_html=True)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Assistant response
    with st.chat_message("assistant"):
        # The spinner provides a simple, built-in loading animation
        with st.spinner("🤖 Analyzing your request and searching for the best products..."):
            # Simulate a small delay for smooth UX transition
            time.sleep(0.5)
            
            try:
                # Convert the Streamlit chat history into a format the agent understands
                # Langchain/Langgraph expects a list of (role, content) tuples
                chat_history = [(msg["role"], msg["content"]) for msg in st.session_state.messages]
                
                # Call the agent with full chat history
                response = run_shopping_agent(chat_history)
                
                # Display response
                st.markdown(response, unsafe_allow_html=True)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                # Trigger a success animation (toast)
                st.toast('Recommendations ready!', icon='✨')
                
            except Exception as e:
                st.error(f"Oops! Something went wrong: {e}")
