
import streamlit as st


def display_sidebar():

    """
    Display dashboard branding and navigation.
    Returns the selected dashboard page.
    """

    st.sidebar.markdown(
        """
        <div style="padding: 10px 0 20px 0;">
            <h2 style="color: #FFFFFF;">
                HR ANALYTICS
            </h2>
            <p style="color: #94A3B8; font-size: 13px;">
                AI Workforce Intelligence
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.markdown("---")

    st.sidebar.markdown("### Dashboard Navigation")

    page = st.sidebar.radio(
        "Select Dashboard",
        [
            "Workforce Overview",
            "Candidate Analytics",
            "Job Change Analysis",
            "Training & Career Insights",
            "Geographic Analytics",
            "Business Insights",
            "Machine Learning Model Insights",
            "AI Job Change Prediction"
        ],
        label_visibility="collapsed"
    )

    st.sidebar.markdown("---")

    st.sidebar.markdown("### Project Information")

    st.sidebar.caption(
        "AI-Powered Job Change Prediction "
        "& Workforce Analytics System"
    )

    st.sidebar.markdown(
        """
        <div style="
            background-color: #17243A;
            padding: 12px;
            border-radius: 8px;
            margin-top: 15px;
        ">
            <p style="color: #AAB8CC; font-size: 12px;">
                TECHNOLOGY STACK
            </p>
            <p style="color: #FFFFFF; font-size: 12px;">
                Python · Streamlit · Plotly
                <br>
                FastAPI · Scikit-learn · MySQL
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    return page
