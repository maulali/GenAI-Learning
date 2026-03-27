from http import client

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from groq import Groq



load_dotenv()

model = init_chat_model("llama-3.1-8b-instant",model_provider="groq")


text = "Machine Learning helps computers learn from data"

response = client.embeddings.create(
    model='text-embdding-3-small',
    input=text
)

print(response.data[0].embedding)