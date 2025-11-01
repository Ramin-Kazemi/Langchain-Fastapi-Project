# chain.py (FINAL VERSION)
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
# 🚨 REMOVED: from langchain.chains import LLMChain
# 💡 ADDED: Import the necessary core components for modern chaining
from langchain_core.runnables import RunnableSequence # We don't strictly need this, but good practice

# Load environment variables from .env file
load_dotenv()

# Check for API Key
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in environment variables.")

# A simple, efficient chain: Prompt -> LLM
llm = ChatOpenAI(temperature=0.1)

# Define a simple prompt template
prompt_template = ChatPromptTemplate.from_template(
    "You are a helpful assistant. Answer the following question concisely: {question}"
)

# 🔑 KEY CHANGE: Create the chain using LCEL (the pipe operator '|')
# This creates a RunnableSequence: Input -> Prompt -> LLM -> Output
simple_chain = prompt_template | llm

def run_chain(question: str) -> str:
    """Runs the LangChain component."""
    # 🔑 KEY CHANGE: Use .invoke() for LCEL chains
    # .invoke() takes a dictionary argument, which is a perfect match for your FastAPI input.
    response = simple_chain.invoke({'question': question})
    
    # The response object from ChatOpenAI is a BaseMessage. 
    # We return the content string for use in FastAPI.
    return response.content