import os
import re
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from app.models.schemas import BestPlan
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda


def _extract_json(text):
    match = re.search(r'\{[\s\S]*\}', text)
    return match.group(0) if match else text

load_dotenv("./.env")
api_google_key = os.getenv("GOOGLE_API_KEY")
parser = JsonOutputParser(pydantic_object=BestPlan)


def create_google_llm(model="gemini-2.5-flash", args={}):
    return ChatGoogleGenerativeAI(model=model, api_key=api_google_key, **args)


def create_hf_llm(repo_id="meta-llama/Meta-Llama-3-8B-Instruct", args={}):
    llm = HuggingFaceEndpoint(repo_id=repo_id, **args)
    return ChatHuggingFace(llm=llm)


def create_best_plan_chain(task_instructions: str):
    prompt = ChatPromptTemplate.from_template(
        """you are an expert in writing creative marketing material.

    three experts created separate writing plans for carrying out the following task.
    your job is to review the three plans, identify the best plan out of the three and provide three reasons for selecting the plan.
    you must strictly follow the format instructions to generate your output.

    Task Instructions:
    {task_instructions}

    Plans:
    {plans}

    Format Instructions:
    {format_instructions}
    """
    )

    prompt = prompt.partial(
        format_instructions=parser.get_format_instructions(),
        task_instructions=task_instructions,
    )

    best_plan_chain = prompt | create_hf_llm() | StrOutputParser() | RunnableLambda(_extract_json) | parser
    return best_plan_chain
