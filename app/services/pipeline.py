from app.chains.generate_plans import generate_plans
from app.chains.best_plan import create_best_plan_chain
from app.chains.generate_passages import create_passages_chain
from app.chains.best_passage import pick_best_passage_chain
from langchain_core.runnables import RunnablePassthrough


def execute_pipeline(task_instructions: str):
    create_plans = generate_plans(task_instructions)
    select_best_plan = create_best_plan_chain(task_instructions)
    create_passages = create_passages_chain(task_instructions)
    pick_best_passage = pick_best_passage_chain(task_instructions)

    pipeline = (
        create_plans
        | RunnablePassthrough.assign(best_plan=select_best_plan)
        | RunnablePassthrough.assign(generated_passages=create_passages)
        | RunnablePassthrough.assign(best_passage=pick_best_passage)
    )

    result = pipeline.invoke({})
    return result
