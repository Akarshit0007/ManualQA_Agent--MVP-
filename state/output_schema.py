from typing import List, Literal
from pydantic import BaseModel, Field


class RequirementAnalaysis(BaseModel):
    feature: str = Field(description="The main feature being tested")
    actor: str = Field(description="The user or system interacting with the feature")
    preconditions: List[str] = Field(default_factory=list, description="Conditions that must be true before testing")
    inputs: List[str] = Field(default_factory=list, description="Inputs required to use the feature")
    buisness_rules: List[str] = Field(default_factory=list, description="Business rules that must be followed")
    expected_behaviour: str = Field(description="What the system should do when the feature works correctly")
    testable_condition: List[str] = Field(default_factory=list, description="Conditions that should be tested")


class TestScenario(BaseModel):
    scenario_id: str = Field(description="Unique identifier for the scenario")
    title: str = Field(description="Short title of the scenario")
    test_type: str = Field(description="Category such as Frontend, Backend, API, Database, Security, Performance")
    category: str = Field(description="Category such as Positive, Negative, Validation, Boundary, Edge Case, Security, Usability")
    description: str = Field(description="Description of what needs to be tested")
    priority: Literal["High", "Medium", "Low"] = Field(
        default="Medium",
        description="Priority of scenario: High, Medium, or Low",
    )


class TestCase(BaseModel):
    test_case_id: str = Field(description="Unique ID of the test case")
    scenario_id: str = Field(description="ID of the test scenario this test belongs to")
    title: str = Field(description="Title of the test case")
    preconditions: List[str] = Field(default_factory=list, description="Conditions that must be satisfied before executing the test")
    test_steps: List[str] = Field(default_factory=list, description="Step-by-step actions performed by the tester")
    expected_result: str = Field(description="Expected result after executing the test steps")
    priority: Literal["High", "Medium", "Low"] = Field(
        default="Medium",
        description="Execution priority of the test case: High, Medium, or Low",
    )
    test_type: str = Field(description="Testing type: Frontend, Backend, API, Database, Security, or Performance")