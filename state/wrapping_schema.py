from typing import List
from pydantic import BaseModel, Field
from state.output_schema import TestScenario
from state.output_schema import TestCase

class TestScenarioList(BaseModel):
  scenarios: List[TestScenario] = Field(description=" Complete Relevant List of Test Scenarios")

class TestCaseList(BaseModel):
  test_cases: List[TestCase] = Field(description=" Complete Relevant List of Test Cases")