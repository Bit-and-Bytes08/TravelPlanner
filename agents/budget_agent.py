from state.travel_state import TravelState
from config.llm import llm

def budget_agent(state:TravelState):
    prompt = f"""
    You are a travel budget expert.

    Destination: {state['destination']}
    Duration: {state['duration']} days
    Available Budget: {state['budget']} PKR

    Estimate expenses for:
    1. Transportation
    2. Accommodation
    3. Food
    4. Activities

    Calculate an estimated total.
    Compare it with the available budget.

    Clearly mention that these are rough estimates,
    not verified current prices.
    """
    response = llm.invoke(prompt)
    return {
        state["budget"]:response.content
    }
