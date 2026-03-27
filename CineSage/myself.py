from random import choice

import streamlit as st
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()


model = init_chat_model(
    "llama-3.1-8b-instant",
    model_provider="groq"
)

print()


choice = input('Enter Your Choice Mode : ')

if choice == 'angry':
    mode='You are a Angry AI agent'
    
elif choice=='sad':
    mode='you are a sad AI agent'
    
elif choice=='funny':
    mode = 'you are a funny AI agent'
    
print(f'Selected Mode : {mode}')
    
while True:
    

    user_prompt = input(f"({mode}) Ask Question : ")
    
    
    if choice == 'angry':
        mode='You are a Angry AI agent'
    
    elif choice=='sad':
        mode='you are a sad AI agent'
    
    elif choice=='funny':
        mode = 'you are a funny AI agent'
    
    if user_prompt == 'stop':
        break

    response = model.invoke(user_prompt)

    print(response.content)
    
    
