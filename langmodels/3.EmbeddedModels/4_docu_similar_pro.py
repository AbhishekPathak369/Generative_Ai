
from langchain_groq import ChatGroq # change from open ai
from dotenv import load_dotenv

load_dotenv()

llm=ChatGroq(model='llama-3.1-8b-instant') # change from oen ai 

result =llm.invoke("What is  capital of UP")

print(result.content)