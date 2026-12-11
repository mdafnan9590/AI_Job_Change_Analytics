

from pathlib import Path
import streamlit as st

# --------------------------------------------------
# IMPORTS
# --------------------------------------------------

from utils.data_loader import load_hr_data
from utils.filters import apply_filters
from utils.insights import generate_business_insights
from utils.api_client import check_api_health

from components.sidebar import display_sidebar
from components.kpi_cards import display_kpi_cards
from components.prediction_form import display_prediction_form
from components.model_insights import display_model_insights

from components.charts import (
    display_target_distribution,
    display_education_analysis,
    display_gender_analysis,
    display_experience_analysis,
    display_company_size_analysis,
    display_training_analysis,
    display_city_analysis,
    display_feature_insights
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Job Change & Workforce Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# LOAD CUSTOM CSS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
CSS_PATH = BASE_DIR / "app" / "styles" / "theme.css"

if CSS_PATH.exists():
    with open(CSS_PATH, "r", encoding="utf-8") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True
        )


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("AI-Powered Job Change Prediction")

st.markdown(
    "### Workforce Analytics & Intelligent Candidate Insights"
)

st.caption(
    "Explore workforce patterns, analyze job-change intention, "
    "and predict candidate intention using Machine Learning."
)

st.markdown("---")


# --------------------------------------------------
# LOAD HR DATASET
# --------------------------------------------------

df = load_hr_data()

if df.empty:
    st.error(
        "Unable to load the HR dataset. "
        "Please check data/processed/cleaned_hr_data.csv."
    )
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

filtered_df = apply_filters(df)


# --------------------------------------------------
# HANDLE EMPTY FILTER RESULTS
# --------------------------------------------------

if filtered_df.empty:
    st.warning(
        "No candidates match the selected filters. "
        "Please adjust your sidebar filters."
    )
    st.stop()


# --------------------------------------------------
# DASHBOARD NAVIGATION
# --------------------------------------------------

page = display_sidebar()


# --------------------------------------------------
# PAGE 1: WORKFORCE OVERVIEW
# --------------------------------------------------

if page == "Workforce Overview":

    st.header("Workforce Overview")

    st.caption(
        "Overall workforce statistics and candidate distribution."
    )

    display_kpi_cards(filtered_df)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        display_target_distribution(filtered_df)

    with col2:
        display_gender_analysis(filtered_df)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        display_education_analysis(filtered_df)

    with col2:
        display_experience_analysis(filtered_df)

elif page == "Machine Learning Model Insights":
    display_model_insights()
    
# --------------------------------------------------
# PAGE 2: CANDIDATE ANALYTICS
# --------------------------------------------------

elif page == "Candidate Analytics":

    st.header("Candidate Analytics")

    st.caption(
        "Analyze candidate demographics, education, "
        "experience, and company profiles."
    )

    display_kpi_cards(filtered_df)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        display_gender_analysis(filtered_df)

    with col2:
        display_education_analysis(filtered_df)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        display_experience_analysis(filtered_df)

    with col2:
        display_company_size_analysis(filtered_df)


# --------------------------------------------------
# PAGE 3: JOB CHANGE ANALYSIS
# --------------------------------------------------

elif page == "Job Change Analysis":

    st.header("Job Change Intention Analysis")

    st.caption(
        "Understand candidate interest in changing jobs "
        "and identify important workforce patterns."
    )

    display_kpi_cards(filtered_df)

    st.markdown("---")

    display_target_distribution(filtered_df)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        display_education_analysis(filtered_df)

    with col2:
        display_experience_analysis(filtered_df)

    st.markdown("---")

    display_company_size_analysis(filtered_df)


# --------------------------------------------------
# PAGE 4: TRAINING & CAREER INSIGHTS
# --------------------------------------------------

elif page == "Training & Career Insights":

    st.header("Training & Career Insights")

    st.caption(
        "Explore training hours and their relationship "
        "with job-change intention."
    )

    display_training_analysis(filtered_df)

    st.markdown("---")

    display_feature_insights(filtered_df)


# --------------------------------------------------
# PAGE 5: GEOGRAPHIC ANALYTICS
# --------------------------------------------------

elif page == "Geographic Analytics":

    st.header("Geographic Analytics")

    st.caption(
        "Analyze candidate distribution across dataset city categories."
    )

    st.info(
        "The city values in this dataset are identifiers, "
        "not geographic coordinates. Therefore, this section "
        "uses city-level charts rather than a geographic map."
    )

    display_city_analysis(filtered_df)

    st.markdown("---")

    display_feature_insights(filtered_df)


# --------------------------------------------------
# PAGE 6: BUSINESS INSIGHTS
# --------------------------------------------------

elif page == "Business Insights":

    st.header("Business Insights")

    st.caption(
        "Key observations generated from the selected workforce data."
    )

    insights = generate_business_insights(filtered_df)

    if insights:

        for index, insight in enumerate(insights, start=1):

            st.markdown(
                f"**{index}.** {insight}"
            )

    else:

        st.info(
            "No business insights are available "
            "for the selected dataset."
        )

    st.markdown("---")

    st.subheader("Filtered Workforce Summary")

    display_kpi_cards(filtered_df)


# --------------------------------------------------
# PAGE 7: AI JOB CHANGE PREDICTION
# --------------------------------------------------

elif page == "AI Job Change Prediction":

    st.header("AI Candidate Prediction")

    st.caption(
        "Predict a candidate's job-change intention "
        "using the trained Random Forest model."
    )

    health = check_api_health()

    if health.get("status") == "error":

        st.warning(
            "FastAPI is currently unavailable. "
            "Start the API server to use candidate predictions."
        )

    else:

        st.success(
            "Prediction API is connected successfully."
        )

    st.markdown("---")

    display_prediction_form()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div class="dashboard-footer">
        AI-Powered Job Change Prediction & Workforce Analytics System
        <br>
        Built with Python, Streamlit, Plotly, FastAPI and Machine Learning
    </div>
    """,
    unsafe_allow_html=True
)
