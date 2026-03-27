from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
load_dotenv()


model = init_chat_model("llama-3.1-8b-instant",model_provider="groq")

messages=[
    
    SystemMessage(content='you are a funny AI agent') # fun way me bat karega 
    
    
    ] # this is use for store history


print("----------welcome to type stop for exit-----------------")

while True:
    
    prompt = input("You : ")
    messages.append(HumanMessage(content=prompt))  # appending of all data 
    if prompt == 'stop':
        break
    

    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print('Bot : ',response.content)
    
    
print(messages)