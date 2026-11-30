from state.output_schema import RequirementAnalaysis
from state.wrapping_schema import TestScenarioList, TestCaseList
from model.brain import llm

structured_requirement_llm = llm.with_structured_output(
    RequirementAnalaysis,
    method="json_schema",
)

structured_scenario_llm = llm.with_structured_output(
    TestScenarioList,
    method="json_schema",
)

structured_test_case_llm = llm.with_structured_output(
    TestCaseList,
    method="json_schema",
)