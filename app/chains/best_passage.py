import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from app.models.schemas import BestPassage
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain.prompts import ChatPromptTemplate

load_dotenv(".env")
hf_api_key = os.getenv("HUGGINGFACEHUB_API_TOKEN")
parser = JsonOutputParser(pydantic_object=BestPassage)


def create_hf_llm(repo_id="meta-llama/Meta-Llama-3-8B-Instruct", args={}):
    llm = HuggingFaceEndpoint(repo_id=repo_id, api_key=hf_api_key, **args)
    return ChatHuggingFace(llm=llm)


def pick_best_passage_chain(task_instructions: str):
    prompt = ChatPromptTemplate.from_template(
        """
    you are an expert in writing creative marketing material.

    three experts were given a writing assignment with task instructions.
    your task is to review the 3 passages and pick the best passage out of the three. 
    provide three reasons why you selected the passage.
    you must strictly follow the format instructions for the generated passages.

    Task Instructions:
    {task_instructions}

    Passages:
    {generated_passages}

    Your output will be in the following format.

    Format Instructions:
    {format_instructions}

    """
    )
    prompt = prompt.partial(
        format_instructions=parser.get_format_instructions(),
        task_instructions=task_instructions,
    )
    best_passage_chain = prompt | create_hf_llm() | parser
    return best_passage_chain
