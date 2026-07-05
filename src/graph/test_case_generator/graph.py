from langgraph.graph import StateGraph, END
from .state import TestCaseState
from .nodes import read_requirement, generate_tests, save_outputs, retry_generate, route_after_validation, validate_tests

def build_graph():
    # Create a graph
    workflow = StateGraph(TestCaseState)
    
    # Add nodes
    workflow.add_node("read",read_requirement)
    workflow.add_node("generate",generate_tests)
    workflow.add_node("save",save_outputs)
    workflow.add_node("retry",retry_generate)
    workflow.add_node("validate",validate_tests)
    workflow.add_node("route",route_after_validation)
    
    # Connect nodes
    workflow.set_entry_point("read")
    workflow.add_edge("read", "generate")
    workflow.add_edge("generate", "validate")
    
    workflow.add_conditional_edges(
        "validate",
        route_after_validation,
        {
            "save": "save",
            "retry": "retry"
        }
    )
    
    workflow.add_edge("retry", "validate")
    
    workflow.add_edge("save", END)
    
    # Compile graph
    return workflow.compile()