from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
gemini=os.getenv("GEMINI_API_KEY")
if(os.getenv("GEMINI_API_KEY") is not None):
    os.environ["GEMINI_API_KEY"] = gemini
# os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")
lchain=os.getenv("LANGCHAIN_API_KEY")
if(os.getenv("LANGCHAIN_API_KEY") is not None):
    os.environ["LANGCHAIN_API_KEY"] = lchain
## Langsmith tracking
#os.environ["LANGCHAIN_TRACING_V2"] = "true"
trace=os.getenv("LANGCHAIN_TRACING_V2")
if(os.getenv("LANGCHAIN_TRACING_V2") is not None):
    os.environ["LANGCHAIN_TRACING_V2"] = trace
#os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

##promot template

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please response to the user queries."),
        ("user","Question: {question}")
    ]
)

## streamlit framework

st.title('Langchain Demo With gemini Pro')
input_text=st.text_input('Search the topic you want')

# Gemini LLM model
if not os.getenv("GEMINI_API_KEY"):
    st.error("Missing Google API Key. Please set GOOGLE_API_KEY or GEMINI_API_KEY in your .env file.")
else:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
    )
    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser

    if input_text:
        st.write(chain.invoke({'question':input_text}))
