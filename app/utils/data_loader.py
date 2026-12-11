
from pathlib import Path

import pandas as pd
import streamlit as st


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Cleaned dataset path
DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_hr_data.csv"


# Required dataset columns
REQUIRED_COLUMNS = [
    "enrollee_id",
    "city",
    "city_development_index",
    "gender",
    "relevent_experience",
    "enrolled_university",
    "education_level",
    "major_discipline",
    "experience",
    "company_size",
    "company_type",
    "last_new_job",
    "training_hours",
    "target",
]


@st.cache_data
def load_hr_data():

    """Load and validate the cleaned HR analytics dataset."""

    try:

        if not DATA_PATH.exists():
            raise FileNotFoundError(
                f"Dataset not found: {DATA_PATH}"
            )

        df = pd.read_csv(DATA_PATH)

        # Check required columns
        missing_columns = [
            col for col in REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing columns: {missing_columns}"
            )

        # Validate target values
        if not df["target"].isin([0, 1]).all():
            raise ValueError(
                "Target column must contain only 0 and 1."
            )

        return df

    except Exception as error:

        st.error(f"Error loading HR dataset: {error}")

        return pd.DataFrame()


def get_data_summary(df):

    """Return basic dataset information."""

    if df.empty:
        return {}

    return {
        "total_candidates": len(df),
        "total_columns": len(df.columns),
        "job_change_candidates": int(
            (df["target"] == 1).sum()
        ),
        "not_looking_candidates": int(
            (df["target"] == 0).sum()
        ),
        "job_change_rate": round(
            (df["target"] == 1).mean() * 100, 2
        ),
    }
