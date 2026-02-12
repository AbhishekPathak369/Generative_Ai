from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

llm=HuggingFaceEndpoint(
   repo_id="HuggingFaceH4/zephyr-7b-beta",
  task="text-generation",
  # model_kwargs=dict(
  #   temperature=0.5,
  #   max_new_tokens=100
  # )

)

model=ChatHuggingFace(llm=llm)

result=model.invoke("Who is ABES ENGG COLLEGE btech?")
print(result.content)