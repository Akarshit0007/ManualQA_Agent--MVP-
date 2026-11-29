from typing import TypedDict, List ,Optional
from output_schema import RequirementAnalaysis
from output_schema import TestScenario
from output_schema import TestCase

class TestState(TypedDict):
  requirement:str
  application_url:str
  requirement_analysis: RequirementAnalaysis
  scenarios: List[TestScenario]
  test_case: List[TestCase]
  excel_file_path: Optional[str]