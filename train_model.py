import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

# Paths
DATA_PATH = os.path.join("data", "cleaned_dataset1.csv")
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "text_classification_model.pkl")


def load_data(path: str):
    """
    Load the dataset and return features X and labels y.
    Expects columns: 'Text' and 'Language'.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found at {path}")

    df = pd.read_csv(path)

    expected_cols = {"Text", "Language"}
    if not expected_cols.issubset(df.columns):
        raise ValueError(
            f"CSV must contain columns {expected_cols}, "
            f"but found {list(df.columns)}"
        )

    X = df["Text"].astype(str)
    y = df["Language"].astype(str)

    return X, y


def build_pipeline():
    """
    Create a Pipeline with TF-IDF vectorizer and Multinomial Naive Bayes classifier.
    """
    pipeline = Pipeline(
        [
            ("tfidf", TfidfVectorizer(
                ngram_range=(1, 2),  # unigrams and bigrams
                max_features=20000
            )),
            ("clf", MultinomialNB()),
        ]
    )
    return pipeline


def main():
    print(f"Loading data from {DATA_PATH}...")
    X, y = load_data(DATA_PATH)

    print("Splitting train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    print("Building model pipeline...")
    model = build_pipeline()

    print("Training model...")
    model.fit(X_train, y_train)

    print("Evaluating model on test set...")
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"\nAccuracy: {acc:.4f}\n")
    print("Classification report:")
    print(classification_report(y_test, y_pred))

    # Create models directory if it does not exist
    os.makedirs(MODEL_DIR, exist_ok=True)

    print(f"Saving model to {MODEL_PATH}...")
    joblib.dump(model, MODEL_PATH)

    print("Training complete.")


if __name__ == "__main__":
    main()
