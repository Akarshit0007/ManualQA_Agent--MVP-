from state.graph_state import TestState
from model.structured_output_schema import structured_test_case_llm

def generate_test_case(state: TestState):
    print("Generating Test Cases")

    scenarios = state["scenarios"]

    # Pass all scenarios to the prompt at once
    prompt = f"""
    You are a Senior Software QA Engineer.
    Generate comprehensive test cases for ALL of the following scenarios:

    {scenarios}

    Return a single combined list of test cases covering every scenario.
    Point To Be noted Think Before Replying
    """

    response = structured_test_case_llm.invoke(prompt)

    # Assuming structured_test_case_llm is configured with TestCaseList,
    # you return its internal list of test cases to match your state definition.
    return {
        "test_case": response.test_cases if hasattr(response, "test_cases") else response
    }