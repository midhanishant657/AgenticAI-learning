from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes
import os 
import openai
from dotenv import load_dotenv

load_dotenv()



openai.api_key = os.getenv("OPENAI_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")

groq_llm = ChatGroq(model_name="qwen/qwen3.8-27b", api_key=groq_api_key)
groq_llm

#1. Create a prompt template 
system_template = "Translate the following into {language}"

prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_template),
        ("human", "{text}")
    ]
)


parser = StrOutputParser()

##create chain 
chain = prompt_template | groq_llm | parser

##App Defination
app = FastAPI(title = "Langchain server", version = "1.0", description = "Langserve is a simple API server using langchain runnable interfaces")


#adding chain routes 
add_routes(app, chain, path = "/chain")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)