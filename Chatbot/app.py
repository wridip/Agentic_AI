import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama  # Correct import
from langchain_core.messages import HumanMessage

# Load environment variables if you have any
load_dotenv()

# Test the connection
llm = ChatOllama(model="qwen2.5")
print("Model loaded successfully!")