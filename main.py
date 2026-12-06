from graph.workflow import build_graph


def main():

    graph = build_graph()

    print("===== AI TRAVEL PLANNER =====")

    destination = input("Enter destination: ")
    duration = int(input("Enter trip duration (days): "))
    budget = int(input("Enter your budget (PKR): "))

    initial_state = {
        "destination": destination,
        "duration": duration,
        "budget": budget,
        "attractions": "",
        "budget_analysis": "",
        "itinerary": ""
    }

    result = graph.invoke(initial_state)

    print("\n===== DESTINATION SUGGESTIONS =====")
    print(result["attractions"])

    print("\n===== BUDGET ANALYSIS =====")
    print(result["budget_analysis"])

    print("\n===== FINAL TRAVEL PLAN =====")
    print(result["itinerary"])


if __name__ == "__main__":
    main()