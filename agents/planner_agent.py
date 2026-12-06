from config.llm import llm
from state.travel_state import TravelState

def planner_agent(state:TravelState):
    prompt = f"""
    You are a professional travel planner.

    Create a day-by-day travel itinerary.

    Destination: {state['destination']}
    Duration: {state['duration']} days

    Attractions:
    {state['attractions']}

    Budget Analysis:
    {state['budget_analysis']}

    Create a simple itinerary.

    Include:
    - Day-wise activities
    - Places to visit
    - Budget considerations
    - Travel tips

    Keep the response organized and simple.
    """
    response = llm.invoke(prompt)

    return {
        "itinerary": response.content
    }
