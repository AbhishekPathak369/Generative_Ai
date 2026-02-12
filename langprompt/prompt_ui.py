from langchain_groq import ChatGroq # change from open ai
from dotenv import load_dotenv
import streamlit as st


load_dotenv()
st.header('Reasearch tool')
user_input = st.text_input('Enter your prompt')

if st.button('Summarize'):
    result = model.invoke(user_input)
    st.write(result.content)


llm=ChatGroq(model='llama-3.1-8b-instant') # change from oen ai 

result =llm.invoke("What is  capital of UP")

print(result.content)