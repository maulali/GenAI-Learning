from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
load_dotenv()


model = init_chat_model("llama-3.1-8b-instant",model_provider="groq")

messages=[
    
    
    
    ] # this is use for store history


print("----------welcome to type stop for exit-----------------")

while True:
    
    prompt = input("You : ")
    messages.append(prompt)  # appending of all data 
    if prompt == 'stop':
        break
    

    response = model.invoke(messages)
    messages.append(response.content)
    print('Bot : ',response.content)
    
    
print(messages)