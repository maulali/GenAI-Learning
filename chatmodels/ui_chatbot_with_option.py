import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

# load env variables
load_dotenv()

# initialize model
model = init_chat_model(
    "llama-3.1-8b-instant",
    model_provider="groq"
)

# page config
st.set_page_config(
    page_title="AI Mood Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🎭 AI Mood Chatbot")

# mode selection UI
mode_option = st.radio(
    "Choose AI Mood",
    ["Angry 😡", "Funny 🤣", "Sad 😢"],
    horizontal=True
)

# define system role
if mode_option == "Angry 😡":
    mode = "You are an angry AI agent"
elif mode_option == "Funny 🤣":
    mode = "You are a funny AI agent"
else:
    mode = "You are a sad AI agent"

st.caption(f"Current Mode: {mode_option}")

st.divider()

# initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=mode)
    ]

# if mode changes → reset system role
if st.session_state.messages[0].content != mode:
    st.session_state.messages = [
        SystemMessage(content=mode)
    ]

# display chat history
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# input box
user_input = st.chat_input("Type your message...")

if user_input:

    if user_input.lower() == "stop":
        st.stop()

    # add user message
    st.session_state.messages.append(
        HumanMessage(content=user_input)
    )

    with st.chat_message("user"):
        st.write(user_input)

    # AI response
    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)