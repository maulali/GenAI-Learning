import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser


class Movie(BaseModel):
    title:str
    release_year:Optional[int]
    genre : List[str]
    director:Optional[str]
    cast:List[str]
    reting:Optional[float] 
    
    
parser = PydanticOutputParser(pydantic_object=Movie)

# load env variables
load_dotenv()

# model
model = init_chat_model(
    "llama-3.1-8b-instant",
    model_provider="groq"
)

prompt = ChatPromptTemplate([
    ('system',"""
     
     Extract movie info from the paragraph
     {format_instructions}
     
     """),
    ("human","{paragraph}") 
])

# ---------------- STREAMLIT UI ---------------- #

st.title("🎬 Movie Info Extractor")

para = st.text_area("Give your paragraph")

if st.button("Extract"):

    final_prompt = prompt.invoke(
        {
            'paragraph': para,
            'format_instructions': parser.get_format_instructions()
        }
    )

    response = model.invoke(final_prompt)

    st.write("Result:")
    st.write(response.content)