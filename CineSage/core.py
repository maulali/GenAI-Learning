import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate

# load env variables
load_dotenv()

# model
model = init_chat_model(
    "llama-3.1-8b-instant",
    model_provider="groq"
)

# page config
st.set_page_config(
    page_title="Information Extractor",
    page_icon="📊"
)

st.title("📊 Smart Information Extractor")

# mode selection
mode = st.radio(
    "Choose Mode",
    ["Movie Summary 🎬", "Song Summary 🎵", "Story Summary 📖"]
)

# templates for each mode
movie_template = """
You are an intelligent information extraction system.

Task:
Extract important movie details from paragraph in key-value format.

Keys:
Movie_Name
Director
Genre
Main_Character
Main_Theme
Story_Summary
Message

Paragraph:
{data}

Output:
"""

song_template = """
You are an intelligent information extraction system.

Task:
Extract important song details from paragraph in key-value format.

Keys:
Song_Name
Singer
Music_Director
Genre
Theme
Mood
Message

Paragraph:
{data}

Output:
"""

story_template = """
You are an intelligent information extraction system.

Task:
Extract important story details from paragraph in key-value format.

Keys:
Title
Main_Character
Setting
Theme
Conflict
Story_Summary
Moral

Paragraph:
{data}

Output:
"""

# choose template
if mode == "Movie Summary 🎬":
    template = movie_template

elif mode == "Song Summary 🎵":
    template = song_template

else:
    template = story_template


prompt = PromptTemplate(
    input_variables=["data"],
    template=template
)

# input box
user_input = st.text_area(
    "Enter paragraph",
    height=200
)

# button
if st.button("Extract Information ✨"):

    if user_input.strip() == "":
        st.warning("Please enter paragraph")

    else:

        final_prompt = prompt.format(data=user_input)

        response = model.invoke(final_prompt)

        st.subheader("Result 📊")

        st.code(response.content)