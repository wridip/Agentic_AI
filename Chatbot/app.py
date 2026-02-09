from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
from dotenv import load_dotenv
import os 
load_dotenv()

# LangSmith tracking
os.environ["LANGCHAIN_TRACKING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")



##Prompt Template

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assisstant. Please response to the user queries"),
        ("user","Question:{question}")
    ]
)

## streamlit framework

st.title('Langchain Demo with Ollama API')
input_text=st.text_input("Search the topic you want")

#Ollama qwen2.5 LLM
llm = Ollama(model="qwen2.5", temperature=0)
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))

