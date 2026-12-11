
import streamlit as st


def apply_filters(df):
    """
    Display workforce filters and return filtered HR data.
    All filter options are selected by default.
    """

    if df.empty:
        return df.copy()

    filtered_df = df.copy()

    st.sidebar.markdown("## Workforce Filters")

    # Categorical filters
    categorical_filters = {
        "Gender": "gender",
        "City": "city",
        "Education Level": "education_level",
        "Experience": "experience",
        "Company Size": "company_size",
        "Company Type": "company_type",
        "University Enrollment": "enrolled_university",
        "Relevant Experience": "relevent_experience",
        "Major Discipline": "major_discipline",
        "Last New Job": "last_new_job",
    }

    for label, column in categorical_filters.items():

        options = sorted(
            df[column].dropna().unique().tolist(),
            key=str
        )

        selected = st.sidebar.multiselect(
            label,
            options=options,
            default=options,
            key=f"filter_{column}"
        )

        # Empty selection means no rows for this filter.
        if not selected:
            filtered_df = filtered_df.iloc[0:0]
            break

        filtered_df = filtered_df[
            filtered_df[column].isin(selected)
        ]

    # Job change intention filter
    if not filtered_df.empty:

        intention_options = {
            "Not Looking for Job Change": 0,
            "Looking for Job Change": 1,
        }

        selected_intention = st.sidebar.multiselect(
            "Job Change Intention",
            options=list(intention_options.keys()),
            default=list(intention_options.keys()),
            key="filter_target"
        )

        selected_targets = [
            intention_options[value]
            for value in selected_intention
        ]

        filtered_df = filtered_df[
            filtered_df["target"].isin(selected_targets)
        ]

    # Training hours filter
    if not filtered_df.empty:

        min_hours = int(df["training_hours"].min())
        max_hours = int(df["training_hours"].max())

        selected_hours = st.sidebar.slider(
            "Training Hours",
            min_value=min_hours,
            max_value=max_hours,
            value=(min_hours, max_hours),
            key="filter_training_hours"
        )

        filtered_df = filtered_df[
            filtered_df["training_hours"].between(
                selected_hours[0],
                selected_hours[1]
            )
        ]

    # City development index filter
    if not filtered_df.empty:

        min_index = float(df["city_development_index"].min())
        max_index = float(df["city_development_index"].max())

        selected_index = st.sidebar.slider(
            "City Development Index",
            min_value=min_index,
            max_value=max_index,
            value=(min_index, max_index),
            step=0.001,
            key="filter_city_development_index"
        )

        filtered_df = filtered_df[
            filtered_df["city_development_index"].between(
                selected_index[0],
                selected_index[1]
            )
        ]

    # Filter summary
    st.sidebar.divider()

    st.sidebar.metric(
        "Filtered Candidates",
        f"{len(filtered_df):,}"
    )

    st.sidebar.caption(
        f"Original dataset: {len(df):,} candidates"
    )

    return filtered_df
