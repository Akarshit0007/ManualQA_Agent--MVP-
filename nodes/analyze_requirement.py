from state.graph_state import TestState
from model.structured_output_schema import structured_requirement_llm


def analyze_requirements(state: TestState):
  print("Analyzing Requirements")

  requirement = state["requirement"]
  prompt = f"""
  You are a Senior Software Qa Enginner
  Analyze The following software requirements
  your responsibility is to understand the requirementa
  before generating test scnearios or test cases

  Extract:

  1.Main feature
  2.The actor or user
  3.Preconditions
  4.Inputs
  5.Buisness rules
  6.Expected behaviour
  7.Testable condition

  Do Not Gernarate detailed test cases
  Use Less Tokens As You can in output donot waste tokens!
  Requirements:

  {requirement}
  """

  result = structured_requirement_llm.invoke(prompt)
  return {
      "requirement_analysis": result
  }