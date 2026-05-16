import pickle

# Load trained RL model
with open(
    "models/q_table.pkl",
    "rb"
) as file:

    q_table = pickle.load(
        file
    )

print(
    "\nAI Food Waste Recommendation System"
)

# Take input
students = int(
    input(
        "Enter expected number of students: "
    )
)

# Create state
state = students // 100

# Check if state exists
if state in q_table:

    best_action = max(
        q_table[state],
        key=q_table[state].get
    )

    print("\nRecommendation:")

    print(
        f"{best_action}"
    )

else:

    print(
        "\nNo recommendation available"
    )