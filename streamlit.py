import os
import streamlit as st
from lib.prompts import SYSTEM_PROMPT
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv ()
api_key = os.getenv('GEMINI_API_KEY')

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(api_version="v1beta"),
)

st.title("This is your Social Media Expert Advisor!")
st.write("I am here toguide you all about Social Media Marketing and Management.")

user_input = st.text_input("Ask anything about Social Media!")
if st.button("Ask!"):
    with st.spinner("Social Media Advisor is digging the depths!"):
        response = client.models.generate_content(
            model = 'gemini-flash-lite-latest', contents=user_input, config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                    ),
        )


    st.write(response.text)
