from state.graph_state import TestState
import pandas as pd


def write_to_excel(state: TestState):
  print("Writing to Excel")

  # 1. Grab test cases from state, or use an empty list if none exist
  test_cases = state["test_case"]

  # 2. Convert Pydantic models to dictionaries (if applicable)
  data = [tc.model_dump() for tc in test_cases]

  # 3. Save directly to Excel using pandas
  file_name = "test_cases.xlsx"
  pd.DataFrame(data).to_excel(file_name, sheet_name="Test Cases", index=False)

  print(f"Excel file '{file_name}' created successfully.")

  return {"excel_file": file_name}