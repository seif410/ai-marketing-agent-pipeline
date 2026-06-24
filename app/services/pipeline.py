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


def _resolve_passage(passages: list[str], passage_no):
    """Map the LLM's 1-based passage number to the actual passage text.

    The selection model reports the winner as a 1-based number; convert it to a
    0-based list index. Out-of-range numbers are clamped to a valid index so a
    stray value never raises instead of returning content.
    """
    if not passages or passage_no is None:
        return None
    index = max(0, min(passage_no - 1, len(passages) - 1))
    return passages[index]


def format_result(result: dict, task: str) -> dict:
    """Reduce the raw merged pipeline dict to the winning passage + its plan."""
    best_passage = result.get("best_passage", {})
    best_plan = result.get("best_plan", {})
    passages = result.get("generated_passages", {}).get("passages", [])

    return {
        "task": task,
        "best_passage": {
            "text": _resolve_passage(passages, best_passage.get("passage_no")),
            "reasons": best_passage.get("reasons", []),
        },
        "selected_plan": {
            "steps": best_plan.get("plan_steps", []),
            "reasons": best_plan.get("reasons_for_selection", ""),
        },
    }
