import os

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from app.models.schemas import ProposedPlans
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import JsonOutputParser
from langchain.prompts import ChatPromptTemplate

load_dotenv(".env")

api_google_key = os.getenv("GOOGLE_API_KEY")
parser = JsonOutputParser(pydantic_object=ProposedPlans)


def create_google_llm(model="gemini-2.5-flash", args={}):
    return ChatGoogleGenerativeAI(model=model, api_key=api_google_key, **args)


def create_hf_llm(repo_id="meta-llama/Meta-Llama-3-8B-Instruct", args={}):
    llm = HuggingFaceEndpoint(repo_id=repo_id, **args)
    return ChatHuggingFace(llm=llm)


def generate_plans(task_instructions: str):
    prompt = ChatPromptTemplate.from_template(
        """
    you are an expert in writing creative marketing material.

    Generate a list of writing plans for executing the task with the following instructions.
    The size of the plans list will be three. Keep the number of steps for each plan between 4 and 10.


    {task_instructions}

    Format Instructructions:
    {format_instructions}

    """
    )

    prompt = prompt.partial(
        format_instructions=parser.get_format_instructions(),
        task_instructions=task_instructions,
    )

    generate_plan_chain = prompt | create_google_llm() | parser

    return generate_plan_chain
