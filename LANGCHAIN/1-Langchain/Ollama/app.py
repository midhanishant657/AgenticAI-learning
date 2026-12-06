import os 
from dotenv import load_dotenv
from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

#lANGSMITH TRACKING
#os.environ['LANGCHAIN_API_KEY']=os.getenv("LANGCHAIN_API_KEY")
#os.environ['LANGCHAIN_TRACING_V2']="true"
#os.environ['LANGCHAIN_PROJECT']=os.getenv("LANGCHAIN_PROJECT")

os.environ['LANGSMITH_API_KEY']=os.getenv("LANGSMITH_API_KEY")
os.environ['LANGSMITH_TRACING']="true"
os.environ['LANGCHAIN_TRACING_V2']="true"
os.environ['LANGSMITH_PROJECT']=os.getenv("LANGSMITH_PROJECT")

## Prompt Template 

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that answers questions about the asked questions"),
        ("user", "Question:{question}")
    ]
)

## streamlit framework for the app
st.title("GenAI App with Ollama(gemma:2b) and Langsmith")

input_text = st.text_input("What question you have in mind?")

## Ollama llm model

llm = Ollama(model="gemma:2b")

output_parser = StrOutputParser()


chain = prompt_template | llm | output_parser

if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)



