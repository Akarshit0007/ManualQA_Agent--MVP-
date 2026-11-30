from state.graph_state import TestState
from model.structured_output_schema import structured_requirement_llm


def analyze_requirements(state: TestState):
    print("Analyzing Requirements")

    requirement = state["requirement"]
    prompt = f"""
You are a Senior Software QA Engineer.
Analyze the following software requirement before generating test scenarios or test cases.

Extract:
1. Main feature
2. The actor or user
3. Preconditions
4. Inputs
5. Business rules
6. Expected behaviour
7. Testable conditions

Do not generate detailed test cases. Keep the output concise.

Requirements:
{requirement}
"""

    for attempt in range(3):
        try:
            result = structured_requirement_llm.invoke(prompt)
            if result is not None:
                return {"requirement_analysis": result}
        except Exception as e:
            if attempt == 2:
                raise e