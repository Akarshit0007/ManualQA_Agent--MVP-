from state.graph_state import TestState
from model.structured_output_schema import structured_scenario_llm

def generate_scenario(state: TestState):
  print("Generating Scenarios")

  requirement_analysis = state["requirement_analysis"]

  prompt = f"""
You are a Senior Software Qa Enginnner.
Generate a comprehensive list of test scenarios
for the following requirement analysis.

Generate MULTIPLE test scenarios.
  Requirements Analysis:
  Feature:
  {requirement_analysis.feature}
  Actor:
  {requirement_analysis.actor}
  Preconditions:
  {requirement_analysis.preconditions}
  Inputs:
  {requirement_analysis.inputs}
  Buisness Rules:
  {requirement_analysis.buisness_rules}
  Expected Behaviour:
  {requirement_analysis.expected_behaviour}
  Testable Conditions:
  {requirement_analysis.testable_condition}

TESTING TYPES

Identify all relevant testing types for this requirement.
Possible testing types are:
1. Frontend
   Test user interface behavior, form validation,
   user interactions, visual behavior, and client-side validation.
2. Backend
   Test server-side business logic, business rules,
   error handling, and backend processing.
3. API
   Test API requests, responses, status codes,
   request validation, response validation, and authentication.
4. Database
   Test data persistence, data integrity,
   data creation, updates, and deletion.
5. Security
   Test authentication, authorization,
   sensitive data handling, and security-related behavior.
6. Performance
   Test response time, load behavior,
   and performance-related requirements.
Only generate scenarios for testing types that are
actually relevant to the requirement.
Do NOT force every requirement to have scenarios
for every testing type.
Think Step By Step To target the edge cases

SCENARIO_CATEGORIES

For each relevant testing type, consider:

- Positive
- Negative
- Validation
- Boundary
- Edge Case
- Error Handling
- Business Rules
- Security
- Usability

Only use categories that are relevant to the requirement.

IMPORTANT_RULES

1. Generate MULTIPLE test scenarios when multiple
   scenarios are relevant.
2. Cover all important testable conditions.
3. Do not generate duplicate scenarios.
4. Do not generate detailed test steps.
5. Focus on WHAT should be tested, not HOW to test it.
6. Assign each scenario a unique scenario ID.
7. Assign priority as High, Medium, or Low.
8. Each scenario must have a testing type such as:
   Frontend, Backend, API, Database, Integration,
   Security, or Performance.
9.  Do not Generate Unecesaary Scenarios if not required.
10. Do not create irrelevant testing scenarios.
11. Think like an experienced manual QA engineer.
"""


  result = structured_scenario_llm.invoke(prompt)
  return {
      "scenarios": result.scenarios
  }