from config.llm import llm 
from state.travel_state import TravelState

def destination_agent(state:TravelState):
    prompt = f"""
    You are a travel destination expert.

    Destination: {state['destination']}
    Duration: {state['duration']} days

    Suggest 5 popular tourist attractions
    and activities for this destination.

    Keep the answer short and simple.
    """
    response = llm.invoke(prompt)
    return {
        state["attractions"]: response.content
    }