# this is sall model we use it locally
#  for pending

from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

text ="Epstein Files case reality?"

vector = embedding.embed_query(text)

print(str(vector))