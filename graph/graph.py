from pathlib import Path
from langgraph.graph import StateGraph, START, END
from state.graph_state import TestState
from nodes.analyze_requirement import analyze_requirements
from nodes.generate_scenario import generate_scenario
from nodes.generate_testcase import generate_test_case
from nodes.excel_generation import write_to_excel

graph = StateGraph(TestState)

graph.add_node("analyze_requirements", analyze_requirements)
graph.add_node("generate_scenario", generate_scenario)
graph.add_node("generate_test_case", generate_test_case)
graph.add_node("write_to_excel", write_to_excel)

graph.add_edge(START, "analyze_requirements")
graph.add_edge("analyze_requirements", "generate_scenario")
graph.add_edge("generate_scenario", "generate_test_case")
graph.add_edge("generate_test_case", "write_to_excel")
graph.add_edge("write_to_excel", END)

workflow = graph.compile()


def export_graph_diagram(output_path: str = "graph.png") -> None:
    try:
        png_data = workflow.get_graph().draw_mermaid_png()
        Path(output_path).write_bytes(png_data)
        print(f"Saved graph diagram to {output_path}")
    except Exception as e:
        print(f"Could not generate PNG: {e}")
        print(workflow.get_graph().draw_mermaid())


if __name__ == "__main__":
    export_graph_diagram()