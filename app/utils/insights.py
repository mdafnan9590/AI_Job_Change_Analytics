
import pandas as pd


def generate_business_insights(df):
    """
    Generate business insights from filtered HR data.
    """

    if df.empty:
        return ["No candidates available for the selected filters."]

    insights = []

    total_candidates = len(df)

    job_change_count = int(
        (df["target"] == 1).sum()
    )

    job_change_rate = (
        job_change_count / total_candidates
    ) * 100

    average_training = df["training_hours"].mean()

    average_development = (
        df["city_development_index"].mean()
    )

    # Overall job-change intention
    insights.append(
        f"{job_change_rate:.2f}% of filtered candidates "
        f"are looking for a job change."
    )

    # Education insight
    education_rates = (
        df.groupby("education_level")["target"]
        .mean()
        .mul(100)
        .sort_values(ascending=False)
    )

    if not education_rates.empty:
        top_education = education_rates.index[0]
        top_education_rate = education_rates.iloc[0]

        insights.append(
            f"{top_education} candidates have the highest "
            f"job-change intention rate at "
            f"{top_education_rate:.2f}%."
        )

    # Experience insight
    experience_rates = (
        df.groupby("experience")["target"]
        .mean()
        .mul(100)
        .sort_values(ascending=False)
    )

    if not experience_rates.empty:
        top_experience = experience_rates.index[0]

        insights.append(
            f"Candidates with {top_experience} years "
            f"of experience have the highest observed "
            f"job-change intention rate."
        )

    # Training insight
    insights.append(
        f"Average training hours among filtered candidates: "
        f"{average_training:.2f} hours."
    )

    # City development insight
    insights.append(
        f"Average city development index: "
        f"{average_development:.3f}."
    )

    # Candidate count
    insights.append(
        f"Analysis is based on {total_candidates:,} "
        f"filtered candidates."
    )

    return insights
