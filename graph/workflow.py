from langgraph.graph import START,END,StateGraph
from state.travel_state import TravelState
from agents.budget_agent import budget_agent
from agents.destination_agent import destination_agent
from agents.planner_agent import planner_agent

def build_graph():
    #create graph
    builder = StateGraph(TravelState)
    #register agent
    builder.add_node("destination",destination_agent)
    builder.add_node("planner",planner_agent)
    builder.add_node("budget_planner",budget_agent)
    #connect agents
    builder.add_edge(START,"destination")
    builder.add_edge("destination", "budget_planner")
    builder.add_edge("budget_planner", "planner")

    return builder.compile()