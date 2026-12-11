
import streamlit as st
import pandas as pd
import plotly.express as px


# Common chart theme
CHART_TEMPLATE = "plotly_dark"

CHART_COLORS = {
    "red": "#E5484D",
    "blue": "#3B82F6",
    "green": "#22C55E",
    "orange": "#F59E0B",
    "purple": "#A78BFA",
    "gray": "#94A3B8",
}


def display_target_distribution(df):
    """Display candidates looking and not looking for a job change."""

    st.subheader("Job Change Intention Distribution")

    target_counts = (
        df["target"]
        .map({
            0: "Not Looking for Job Change",
            1: "Looking for Job Change"
        })
        .value_counts()
        .reset_index()
    )

    target_counts.columns = ["Category", "Candidates"]

    fig = px.pie(
        target_counts,
        names="Category",
        values="Candidates",
        hole=0.55,
        color="Category",
        color_discrete_map={
            "Looking for Job Change": CHART_COLORS["red"],
            "Not Looking for Job Change": CHART_COLORS["blue"],
        },
        template=CHART_TEMPLATE,
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig.update_layout(
        height=380,
        margin=dict(l=10, r=10, t=30, b=10),
        legend_title_text=""
    )

    st.plotly_chart(fig, width="stretch")


def display_education_analysis(df):
    """Analyze job change intention by education level."""

    st.subheader("Education Level Analysis")

    analysis = (
        df.groupby("education_level", dropna=False)
        .agg(
            Total_Candidates=("target", "count"),
            Looking_For_Change=("target", "sum")
        )
        .reset_index()
    )

    analysis["Job_Change_Rate"] = (
        analysis["Looking_For_Change"]
        / analysis["Total_Candidates"] * 100
    )

    analysis = analysis.sort_values(
        "Job_Change_Rate",
        ascending=True
    )

    fig = px.bar(
        analysis,
        x="Job_Change_Rate",
        y="education_level",
        orientation="h",
        text=analysis["Job_Change_Rate"].round(1),
        color="Job_Change_Rate",
        color_continuous_scale="Reds",
        template=CHART_TEMPLATE,
        labels={
            "education_level": "Education Level",
            "Job_Change_Rate": "Job Change Intention (%)"
        }
    )

    fig.update_layout(
        height=400,
        margin=dict(l=10, r=10, t=30, b=10),
        coloraxis_showscale=False
    )

    st.plotly_chart(fig, width="stretch")


def display_gender_analysis(df):
    """Display job change intention by gender."""

    st.subheader("Gender-wise Job Change Analysis")

    analysis = (
        df.groupby("gender", dropna=False)
        .agg(
            Total_Candidates=("target", "count"),
            Looking_For_Change=("target", "sum")
        )
        .reset_index()
    )

    analysis["Job_Change_Rate"] = (
        analysis["Looking_For_Change"]
        / analysis["Total_Candidates"] * 100
    )

    fig = px.bar(
        analysis,
        x="gender",
        y="Job_Change_Rate",
        color="gender",
        text=analysis["Job_Change_Rate"].round(1),
        template=CHART_TEMPLATE,
        labels={
            "gender": "Gender",
            "Job_Change_Rate": "Job Change Intention (%)"
        },
        color_discrete_sequence=[
            CHART_COLORS["red"],
            CHART_COLORS["blue"],
            CHART_COLORS["purple"],
            CHART_COLORS["orange"],
        ]
    )

    fig.update_layout(
        height=380,
        showlegend=False,
        margin=dict(l=10, r=10, t=30, b=10)
    )

    st.plotly_chart(fig, width="stretch")


def display_experience_analysis(df):
    """Analyze job change intention by work experience."""

    st.subheader("Experience-wise Analysis")

    analysis = (
        df.groupby("experience", dropna=False)
        .agg(
            Total_Candidates=("target", "count"),
            Looking_For_Change=("target", "sum")
        )
        .reset_index()
    )

    analysis["Job_Change_Rate"] = (
        analysis["Looking_For_Change"]
        / analysis["Total_Candidates"] * 100
    )

    fig = px.bar(
        analysis,
        x="experience",
        y="Job_Change_Rate",
        text=analysis["Job_Change_Rate"].round(1),
        color="Job_Change_Rate",
        color_continuous_scale="Reds",
        template=CHART_TEMPLATE,
        labels={
            "experience": "Years of Experience",
            "Job_Change_Rate": "Job Change Intention (%)"
        }
    )

    fig.update_layout(
        height=380,
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=30, b=10)
    )

    st.plotly_chart(fig, width="stretch")


def display_company_size_analysis(df):
    """Display job change intention by company size."""

    st.subheader("Company Size Analysis")

    analysis = (
        df.groupby("company_size", dropna=False)
        .agg(
            Total_Candidates=("target", "count"),
            Looking_For_Change=("target", "sum")
        )
        .reset_index()
    )

    analysis["Job_Change_Rate"] = (
        analysis["Looking_For_Change"]
        / analysis["Total_Candidates"] * 100
    )

    fig = px.bar(
        analysis,
        x="company_size",
        y="Job_Change_Rate",
        text=analysis["Job_Change_Rate"].round(1),
        color="Job_Change_Rate",
        color_continuous_scale="Reds",
        template=CHART_TEMPLATE,
        labels={
            "company_size": "Company Size",
            "Job_Change_Rate": "Job Change Intention (%)"
        }
    )

    fig.update_layout(
        height=380,
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=30, b=10)
    )

    st.plotly_chart(fig, width="stretch")


def display_training_analysis(df):
    """Analyze training hours and job change intention."""

    st.subheader("Training Hours Analysis")

    fig = px.histogram(
        df,
        x="training_hours",
        color=df["target"].map({
            0: "Not Looking for Job Change",
            1: "Looking for Job Change"
        }),
        nbins=30,
        barmode="overlay",
        opacity=0.75,
        template=CHART_TEMPLATE,
        color_discrete_map={
            "Looking for Job Change": CHART_COLORS["red"],
            "Not Looking for Job Change": CHART_COLORS["blue"],
        },
        labels={
            "training_hours": "Training Hours",
            "count": "Number of Candidates",
            "color": "Job Change Intention"
        }
    )

    fig.update_layout(
        height=400,
        margin=dict(l=10, r=10, t=30, b=10)
    )

    st.plotly_chart(fig, width="stretch")


def display_city_analysis(df):
    """Display cities with the highest job change intention rates."""

    st.subheader("City-wise Job Change Analysis")

    analysis = (
        df.groupby("city", dropna=False)
        .agg(
            Total_Candidates=("target", "count"),
            Looking_For_Change=("target", "sum")
        )
        .reset_index()
    )

    analysis["Job_Change_Rate"] = (
        analysis["Looking_For_Change"]
        / analysis["Total_Candidates"] * 100
    )

    analysis = analysis.sort_values(
        "Total_Candidates",
        ascending=False
    ).head(15)

    fig = px.bar(
        analysis.sort_values("Total_Candidates"),
        x="Total_Candidates",
        y="city",
        orientation="h",
        color="Job_Change_Rate",
        text="Total_Candidates",
        color_continuous_scale="Reds",
        template=CHART_TEMPLATE,
        labels={
            "city": "City",
            "Total_Candidates": "Number of Candidates",
            "Job_Change_Rate": "Job Change Intention (%)"
        }
    )

    fig.update_layout(
        height=500,
        margin=dict(l=10, r=10, t=30, b=10)
    )

    st.plotly_chart(fig, width="stretch")


def display_feature_insights(df):
    """Display important workforce characteristics."""

    st.subheader("Workforce Feature Insights")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Average Training Hours by Job Intention**")

        training_data = (
            df.groupby("target")["training_hours"]
            .mean()
            .reset_index()
        )

        training_data["Job Intention"] = training_data["target"].map({
            0: "Not Looking",
            1: "Looking for Change"
        })

        fig1 = px.bar(
            training_data,
            x="Job Intention",
            y="training_hours",
            color="Job Intention",
            text=training_data["training_hours"].round(1),
            template=CHART_TEMPLATE,
            color_discrete_map={
                "Not Looking": CHART_COLORS["blue"],
                "Looking for Change": CHART_COLORS["red"],
            },
            labels={
                "training_hours": "Average Training Hours"
            }
        )

        fig1.update_layout(
            height=350,
            showlegend=False
        )

        st.plotly_chart(fig1, width="stretch")

    with col2:
        st.markdown("**Average City Development Index**")

        city_data = (
            df.groupby("target")["city_development_index"]
            .mean()
            .reset_index()
        )

        city_data["Job Intention"] = city_data["target"].map({
            0: "Not Looking",
            1: "Looking for Change"
        })

        fig2 = px.bar(
            city_data,
            x="Job Intention",
            y="city_development_index",
            color="Job Intention",
            text=city_data["city_development_index"].round(3),
            template=CHART_TEMPLATE,
            color_discrete_map={
                "Not Looking": CHART_COLORS["blue"],
                "Looking for Change": CHART_COLORS["red"],
            },
            labels={
                "city_development_index": "Average Development Index"
            }
        )

        fig2.update_layout(
            height=350,
            showlegend=False
        )

        st.plotly_chart(fig2, width="stretch")
