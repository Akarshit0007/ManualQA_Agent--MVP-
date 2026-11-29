from output_schema import  RequirementAnalaysis
from wrapping_schema import TestScenarioList
from wrapping_schema import TestCaseList
from model.brain import llm

structured_requirement_llm = llm.with_structured_output(
    RequirementAnalaysis
)

structured_scenario_llm = llm.with_structured_output(
    TestScenarioList
)
structured_test_case_llm = llm.with_structured_output(
    TestCaseList
)