
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Custom heading
st.title("🤖 AI Chatbot")
st.caption("Your personal AI assistant powered by Groq")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    st.write("Welcome to your AI assistant!")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Powered by Python, Streamlit and Groq")

# Get API key
try:
    api_key = st.secrets["GROQ_API_KEY"]
    client = Groq(api_key=api_key)
except Exception:
    st.error(
        "API key not found. Please check your "
        ".streamlit/secrets.toml file."
    )
    st.stop()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_prompt = st.chat_input("Ask me anything...")

if user_prompt:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_prompt}
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Prepare conversation
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful, friendly AI assistant. "
                "Give clear and accurate answers. "
                "Explain difficult topics in simple language."
            )
        }
    ] + st.session_state.messages

    # Generate AI response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()

        try:
            stream = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                temperature=0.7,
                max_completion_tokens=2048,
                stream=True
            )

            full_response = ""

            for chunk in stream:
                content = chunk.choices[0].delta.content

                if content:
                    full_response += content
                    response_placeholder.markdown(
                        full_response + "▌"
                    )

            response_placeholder.markdown(full_response)

            # Save assistant response
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": full_response
                }
            )

        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")
