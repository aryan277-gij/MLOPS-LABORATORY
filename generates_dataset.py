import pandas as pd
import numpy as np

# Random seed
np.random.seed(42)

# Number of records
rows = 1000

# Student count
students = np.random.randint(
    100,
    1000,
    rows
)

# Weather condition
weather = np.random.choice(
    ['Sunny', 'Rainy', 'Cloudy'],
    rows
)

# Menu type
menu = np.random.choice(
    ['Rice', 'Chapati', 'Mixed'],
    rows
)

# Holiday
holiday = np.random.randint(
    0,
    2,
    rows
)

# Special event
special_event = np.random.randint(
    0,
    2,
    rows
)

# Food prepared
food_prepared = (
    students
    * np.random.uniform(
        0.8,
        1.2,
        rows
    )
)

# Food consumed
food_consumed = (
    food_prepared
    * np.random.uniform(
        0.7,
        0.95,
        rows
    )
)

# Food waste
food_waste = (
    food_prepared
    - food_consumed
)

# Create dataframe
df = pd.DataFrame({
    "students": students,
    "weather": weather,
    "menu": menu,
    "holiday": holiday,
    "special_event": special_event,
    "food_prepared": food_prepared,
    "food_consumed": food_consumed,
    "food_waste": food_waste
})

# Save CSV file
df.to_csv(
    "data/raw/food_waste_data.csv",
    index=False
)

print(
    "Dataset created successfully!"
)