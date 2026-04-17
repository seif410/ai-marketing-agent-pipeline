import os

from langchain_google_genai import ChatGoogleGenerativeAI
from app.models.schemas import ProposedPassages
from langchain_core.output_parsers import JsonOutputParser
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv(".env")
hf_api_key = os.getenv("HUGGINGFACEHUB_API_TOKEN")
api_google_key = os.getenv("GOOGLE_API_KEY")
parser = JsonOutputParser(pydantic_object=ProposedPassages)


def create_google_llm(model="gemini-2.5-flash", args={}):
    return ChatGoogleGenerativeAI(model=model, api_key=api_google_key, **args)


def create_hf_llm(repo_id="meta-llama/Meta-Llama-3-8B-Instruct", args={}):
    llm = HuggingFaceEndpoint(repo_id=repo_id, api_key=hf_api_key, **args)
    return ChatHuggingFace(llm=llm)


def create_passages_chain(task_instructions: str):
    prompt = ChatPromptTemplate.from_template(
        """
    You are a writer for marketing material.
    Create three passages using the following task instructions and the provided plan.
    You must strictly follow the format instructions for the generated passages.

    Task Instructions:
    {task_instructions}

    Plan:
    {best_plan}

    Format Instructions:
    {format_instructions}

    """
    )
    prompt = prompt.partial(
        format_instructions=parser.get_format_instructions(),
        task_instructions=task_instructions,
    )
    create_passages_chain = prompt | create_google_llm() | parser
    return create_passages_chain
