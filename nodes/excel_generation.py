import pandas as pd
from state.graph_state import TestState


def write_to_excel(state: TestState) -> dict[str, str]:
    print("Writing to Excel")

    test_cases = state.get("test_case") or []
    rows = []

    for tc in test_cases:
        row = tc.model_dump() if hasattr(tc, "model_dump") else dict(tc)
        if isinstance(row.get("preconditions"), list):
            row["preconditions"] = "\n".join(row["preconditions"])
        if isinstance(row.get("test_steps"), list):
            row["test_steps"] = "\n".join(
                f"{idx}. {step}" for idx, step in enumerate(row["test_steps"], start=1)
            )
        rows.append(row)

    file_name = "test_cases.xlsx"
    df = pd.DataFrame(rows)
    df.to_excel(file_name, sheet_name="Test Cases", index=False)

    print(f"Excel file '{file_name}' created successfully.")
    return {"excel_file_path": file_name}