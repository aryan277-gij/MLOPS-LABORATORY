import pandas as pd
import numpy as np
import pickle

# Load processed dataset
print("Loading processed dataset...")

df = pd.read_csv(
    "data/processed/processed_food_data.csv"
)

print("Dataset loaded!")

# Define actions
actions = [
    "Reduce 20%",
    "Reduce 10%",
    "Normal",
    "Increase 10%"
]

# Create Q-table
q_table = {}

# Reward function
def calculate_reward(
    waste
):

    if waste < 20:
        return 10

    elif waste < 50:
        return 5

    else:
        return -10


print("Training RL agent...")

# Training loop
for index, row in df.iterrows():

    state = int(
        row["students"] // 100
    )

    waste = row[
        "food_waste"
    ]

    reward = calculate_reward(
        waste
    )

    # Random action
    action = np.random.choice(
        actions
    )

    if state not in q_table:
        q_table[state] = {}

    if action not in q_table[state]:
        q_table[state][action] = 0

    # Update Q-value
    q_table[state][action] += reward

print("Training completed!")

# Save model
with open(
    "models/q_table.pkl",
    "wb"
) as file:

    pickle.dump(
        q_table,
        file
    )

print(
    "RL model saved successfully!"
)