import streamlit as st
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
# Change this:
# from langchain.prompts import PromptTemplate

# To this:
from langchain_core.prompts import PromptTemplate
load_dotenv()

# 1. Model Setup
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("📄 AI Research Summarizer")

# 2. UI Inputs (Matching your image)
paper_input = st.selectbox("Select Research Paper Name", [
    "Attention Is All You Need",
    "BERT: Pre-training of Deep Bidirectional Transformers",
    "GPT-3: Language Models are Few-Shot Learners",
    "Diffusion Models Beat GANs on Image Synthesis"
])

style_input = st.selectbox("Select Explanation Style", [
    "Beginner-Friendly", 
    "Technical", 
    "Code-Oriented", 
    "Mathematical"
])

length_input = st.selectbox("Select Explanation Length", [
    "Short (1-2 paragraphs)", 
    "Medium (3-5 paragraphs)", 
    "Long (detailed explanation)"
])

# 3. Define the Template
template = PromptTemplate(
    input_variables=["paper_input", "style_input", "length_input"],
    template="""
    Please summarize the research paper titled "{paper_input}" with the following specifications:
    Explanation Style: {style_input}
    Explanation Length: {length_input}
    
    1. Mathematical Details:
    (Provide a summary based on the style requested above)
    """
)

# 4. Trigger and Invoke
if st.button("Summarize"):
    # Create the formatted string from the template
    formatted_prompt = template.format(
        paper_input=paper_input,
        style_input=style_input,
        length_input=length_input
    )
    
    with st.spinner("Analyzing paper..."):
        result = llm.invoke(formatted_prompt)
        st.divider()
        st.markdown(result.content)