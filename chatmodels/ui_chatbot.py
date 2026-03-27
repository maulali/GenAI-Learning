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

print("chose your AI model")
print("press 1 for angry mode")
print("press 2 for funny mode")
print("press 3 for sad mode")


choice = int(input('Tell your response : - '))

if choice == 1:
    mode="You are an angry AI agent "
    
elif choice == 2:
    mode= 'You are a funny AI agent'
    
elif choice == 3:
    mode = 'You are sad AI agent'

# page config
st.set_page_config(page_title="Funny AI Chatbot", page_icon="🤖")

st.title("🤣 Funny AI Chatbot")
st.write("Type **stop** to end conversation")

# initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="you are a Sad AI agent")
    ]

# display previous messages
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)

# input box
user_input = st.chat_input("Type your message...")

if user_input:

    if user_input.lower() == "stop":
        st.stop()

    # store user message
    st.session_state.messages.append(
        HumanMessage(content=user_input)
    )

    st.chat_message("user").write(user_input)

    # get response
    response = model.invoke(st.session_state.messages)

    # store AI response
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    st.chat_message("assistant").write(response.content)