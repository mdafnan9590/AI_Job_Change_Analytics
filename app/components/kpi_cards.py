
import streamlit as st


def display_kpi_cards(df):
    """
    Display dynamic workforce KPI cards.
    """

    total_candidates = len(df)

    job_change_candidates = int(
        (df["target"] == 1).sum()
    )

    not_looking_candidates = int(
        (df["target"] == 0).sum()
    )

    job_change_rate = (
        job_change_candidates / total_candidates * 100
        if total_candidates > 0
        else 0
    )

    average_training_hours = (
        df["training_hours"].mean()
        if total_candidates > 0
        else 0
    )

    st.markdown(
        """
        <style>
        .kpi-card {
            background: linear-gradient(
                135deg, #17243A, #202F49
            );
            padding: 22px 20px;
            border-radius: 12px;
            border: 1px solid #34445F;
            min-height: 125px;
        }

        .kpi-title {
            color: #AAB8CC;
            font-size: 14px;
            margin-bottom: 12px;
        }

        .kpi-value {
            color: #FFFFFF;
            font-size: 29px;
            font-weight: 700;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    kpi_data = [
        (
            "TOTAL CANDIDATES",
            f"{total_candidates:,}"
        ),
        (
            "LOOKING FOR JOB CHANGE",
            f"{job_change_candidates:,}"
        ),
        (
            "JOB CHANGE INTENTION",
            f"{job_change_rate:.2f}%"
        ),
        (
            "AVERAGE TRAINING HOURS",
            f"{average_training_hours:.2f}"
        )
    ]

    columns = st.columns(4)

    for column, (title, value) in zip(columns, kpi_data):

        with column:

            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-title">{title}</div>
                    <div class="kpi-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
