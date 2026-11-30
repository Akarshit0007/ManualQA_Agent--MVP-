from state.graph_state import TestState
from model.structured_output_schema import structured_test_case_llm


def generate_test_case(state: TestState):
    print("Generating Test Cases")

    scenarios = state.get("scenarios") or []
    all_test_cases = []

    for scenario in scenarios:
        prompt = f"""
You are a Senior Software QA Engineer.
Generate detailed manual test cases for the following test scenario:

Scenario ID: {scenario.scenario_id}
Title: {scenario.title}
Test Type: {scenario.test_type}
Category: {scenario.category}
Priority: {scenario.priority}
Description: {scenario.description}

Ensure every generated test case uses scenario_id "{scenario.scenario_id}".
"""
        for attempt in range(3):
            try:
                response = structured_test_case_llm.invoke(prompt)
                if response and getattr(response, "test_cases", None):
                    all_test_cases.extend(response.test_cases)
                    break
            except Exception as e:
                if attempt == 2:
                    raise e

    return {"test_case": all_test_cases}