
import streamlit as st

from utils.api_client import (
    check_api_health,
    predict_job_change
)


def display_prediction_form():
    """Display candidate details form and call the FastAPI prediction endpoint."""

    st.subheader("AI-Powered Job Change Prediction")

    st.write(
        "Enter candidate information to estimate whether the candidate "
        "is looking for a job change."
    )

    # Check API connection
    health = check_api_health()

    if health.get("model_loaded") and health.get("preprocessor_loaded"):
        st.success("Prediction API connected. ML model is ready.")
    else:
        st.warning(
            "Prediction API is not ready. Start the FastAPI server "
            "before making predictions."
        )
        with st.expander("API connection details"):
            st.write(health)
        return

    st.divider()

    with st.form("job_change_prediction_form"):

        st.markdown("### Candidate Information")

        col1, col2 = st.columns(2)

        with col1:
            city = st.text_input(
                "City",
                value="city_103",
                help="Enter a valid dataset city code, such as city_103."
            )

            city_development_index = st.number_input(
                "City Development Index",
                min_value=0.0,
                max_value=1.0,
                value=0.920,
                step=0.001,
                format="%.3f"
            )

            gender = st.selectbox(
                "Gender",
                ["Male", "Female", "Other", "Unknown"]
            )

            relevent_experience = st.selectbox(
                "Relevant Experience",
                [
                    "Has relevent experience",
                    "No relevent experience"
                ]
            )

            enrolled_university = st.selectbox(
                "Enrolled University",
                [
                    "no_enrollment",
                    "Full time course",
                    "Part time course",
                    "Unknown"
                ]
            )

            education_level = st.selectbox(
                "Education Level",
                [
                    "Graduate",
                    "Masters",
                    "High School",
                    "Phd",
                    "Primary School",
                    "Unknown"
                ]
            )

        with col2:
            major_discipline = st.selectbox(
                "Major Discipline",
                [
                    "STEM",
                    "Business Degree",
                    "Humanities",
                    "Arts",
                    "No Major",
                    "Other",
                    "Unknown"
                ]
            )

            experience = st.selectbox(
                "Years of Experience",
                [
                    "<1", "1", "2", "3", "4", "5",
                    "6", "7", "8", "9", "10", "11",
                    "12", "13", "14", "15", "16",
                    "17", "18", "19", "20", ">20"
                ],
                index=5
            )

            company_size = st.selectbox(
                "Company Size",
                [
                    "Unknown",
                    "<10",
                    "10-49",
                    "50-99",
                    "100-500",
                    "500-999",
                    "1000-4999",
                    "5000-9999",
                    "10000+"
                ]
            )

            company_type = st.selectbox(
                "Company Type",
                [
                    "Pvt Ltd",
                    "Funded Startup",
                    "Early Stage Startup",
                    "Public Sector",
                    "NGO",
                    "Other",
                    "Unknown"
                ]
            )

            last_new_job = st.selectbox(
                "Last New Job",
                ["never", "1", "2", "3", "4", ">4", "Unknown"],
                index=1
            )

            training_hours = st.number_input(
                "Training Hours",
                min_value=0,
                max_value=10000,
                value=36,
                step=1
            )

        st.divider()

        submitted = st.form_submit_button(
            "Predict Job Change Intention",
            type="primary",
            width="stretch"
        )

    if submitted:

        if not city.strip():
            st.error("Please enter a city code.")
            return

        candidate_data = {
            "city": city.strip(),
            "city_development_index": city_development_index,
            "gender": gender,
            "relevent_experience": relevent_experience,
            "enrolled_university": enrolled_university,
            "education_level": education_level,
            "major_discipline": major_discipline,
            "experience": experience,
            "company_size": company_size,
            "company_type": company_type,
            "last_new_job": last_new_job,
            "training_hours": training_hours
        }

        with st.spinner("Analyzing candidate information..."):
            result = predict_job_change(candidate_data)

        if result.get("status") == "error":
            st.error("Prediction failed. Please check the API.")
            st.write(result.get("message"))
            return

        prediction = result.get("prediction")
        label = result.get("prediction_label", result.get("label"))

        probability_change = result.get("probability_job_change")
        probability_no_change = result.get("probability_no_job_change")

        st.divider()
        st.markdown("### Prediction Result")

        if prediction == 1:
            st.warning(
                "The model predicts that this candidate is looking "
                "for a job change."
            )
        elif prediction == 0:
            st.success(
                "The model predicts that this candidate is not looking "
                "for a job change."
            )
        else:
            st.error("The API returned an unexpected prediction.")
            st.write(result)
            return

        if label:
            st.write(f"**Prediction:** {label}")

        col1, col2 = st.columns(2)

        with col1:
            if probability_change is not None:
                st.metric(
                    "Probability of Job Change",
                    f"{float(probability_change) * 100:.2f}%"
                )

        with col2:
            if probability_no_change is not None:
                st.metric(
                    "Probability of No Job Change",
                    f"{float(probability_no_change) * 100:.2f}%"
                )

        st.caption(
            "This is a machine-learning estimate based on the supplied "
            "candidate information. It is not a confirmed employment decision."
        )

        with st.expander("View submitted candidate information"):
            st.json(candidate_data)

        with st.expander("View complete API response"):
            st.json(result)
