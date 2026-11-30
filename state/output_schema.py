from typing import TypedDict, List, Dict, Any, Optional, Annotated, Literal
from pydantic import BaseModel, Field

class RequirementAnalaysis(BaseModel):
  feature: str = Field(description ="The main feature Being Tested")
  actor: str = Field(description ="The User or System interacting with the feature")
  preconditions: List[str] = Field(description ="Conditions That Must Be True Before Testing")
  inputs: List[str] = Field(description ="inputs required to use the feature")
  buisness_rules: List[str] = Field(description ="Buisness rule that must be followed")
  expected_behaviour: str = Field(description ="What system should do when the feature works correctly")
  testable_condition: List[str] = Field(description ="Conditions that Should Be tested")


class TestCase(BaseModel):
  test_case_id:str = Field(description= "unique ID of the test case")
  scenario_id: str= Field(description= "ID of the test scenario this test belongs to")
  Title: str= Field(description= "Title of the test case")
  preconditions: List[str] = Field(description ="Conditions That Must Be Satisfied Before executing the test")
  test_steps: List[str] = Field(description="Step-by-step actions performed by the tester")
  expected_result: str = Field(description="Expected result after executing the tests step")
  priority: str = Field(description="Data required to execute the test case")
  test_type: str = Field(description ="testing type: Frontend, Backend, API, Database, Security, or Performance")


class TestScenario(BaseModel):
  scenario_id: str = Field(description="Unique Identifier for the Scenario")
  title: str = Field(description="Short Title of the Scenario")
  test_type: str = Field(description="Category of Scenario Such as Frontend, Backend, API, Database, Security, Performance")
  category: str = Field(description="Category such as Positive, Negative, Validation, Boundary, Edge Case, Security, or Usability")
  description: str = Field(description="Description of the Scenario what needs to be tested")
  priority: Literal["High", "Medium", "Low"] = Field(
    default="Medium",
    description="Priority Of Scenario: High, Medium, or Low",
  )