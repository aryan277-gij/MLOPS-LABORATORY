import pandas as pd
from sklearn.preprocessing import LabelEncoder


def preprocess_data():

    print("Loading dataset...")

    # Load dataset
    df = pd.read_csv(
        "data/raw/food_waste_data.csv"
    )

    print("Dataset loaded successfully!")

    # Remove missing values
    df.dropna(inplace=True)

    print("Missing values removed")

    # Label encoders
    weather_encoder = LabelEncoder()
    menu_encoder = LabelEncoder()

    # Encode categorical columns
    df["weather"] = (
        weather_encoder.fit_transform(
            df["weather"]
        )
    )

    df["menu"] = (
        menu_encoder.fit_transform(
            df["menu"]
        )
    )

    print("Encoding completed")

    # Save processed data
    df.to_csv(
        "data/processed/processed_food_data.csv",
        index=False
    )

    print(
        "Processed dataset saved!"
    )


if __name__ == "__main__":
    preprocess_data()