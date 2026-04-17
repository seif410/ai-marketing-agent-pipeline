from pydantic import BaseModel, Field


class Plan(BaseModel):
    plan_number: int = Field(description="this is the plan number")
    plan_steps: list[str] = Field(description="these are the plan steps")


class ProposedPlans(BaseModel):
    plans: list[Plan] = Field(description="these are the proposed plans")


class BestPlan(BaseModel):
    Plan_number: int = Field(description="this is the best plan number")
    plan_steps: list[str] = Field(description="these are the best plan steps")
    reasons_for_selection: str = Field(
        description="these are the reasons for selecting this plan"
    )


class ProposedPassages(BaseModel):
    passages: list[str] = Field(description="these are the proposed passages")


class BestPassage(BaseModel):
    passage_no: int = Field(description="this is the best passage number")
    reasons: list[str] = Field(
        description="these are the reasons for selecting this passage"
    )
