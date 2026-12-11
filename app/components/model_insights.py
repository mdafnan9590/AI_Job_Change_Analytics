
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def display_model_comparison():

    st.markdown("### Model Performance Comparison")

    comparison_data = pd.DataFrame({
        "Model": [
            "Logistic Regression",
            "Random Forest",
            "Gradient Boosting",
            "Tuned Random Forest"
        ],
        "Accuracy": [78.08, 78.03, 79.28, 79.59],
        "Precision": [60.00, 54.88, 59.10, 56.64],
        "Recall": [36.13, 66.49, 54.76, 77.28],
        "F1 Score": [45.10, 60.13, 56.85, 65.37]
    })

    comparison_long = comparison_data.melt(
        id_vars="Model",
        var_name="Metric",
        value_name="Score"
    )

    fig = px.bar(
        comparison_long,
        x="Model",
        y="Score",
        color="Metric",
        barmode="group",
        title="Performance Comparison of ML Models",
        template="plotly_dark",
        text_auto=".2f"
    )

    fig.update_layout(
        height=500,
        yaxis_title="Score (%)",
        xaxis_title="Machine Learning Model",
        yaxis_range=[0, 100],
        legend_title="Evaluation Metrics"
    )

    st.plotly_chart(fig, width="stretch")


def display_model_insights():

    st.markdown("## Machine Learning Model Insights")

    st.markdown(
        "Performance evaluation of the Tuned Random Forest model."
    )

    # Model Performance
    st.markdown("### Model Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", "79.59%")
    col2.metric("Precision", "56.64%")
    col3.metric("Recall", "77.28%")
    col4.metric("F1 Score", "65.37%")

    st.divider()

    # Model Comparison
    display_model_comparison()

    st.divider()

    # Confusion Matrix
    st.markdown("### Confusion Matrix")

    confusion_matrix = [
        [2312, 565],
        [217, 738]
    ]

    fig = go.Figure(
        data=go.Heatmap(
            z=confusion_matrix,
            x=["Predicted: Not Looking", "Predicted: Looking"],
            y=["Actual: Not Looking", "Actual: Looking"],
            colorscale="Blues",
            showscale=True,
            text=[
                ["2312", "565"],
                ["217", "738"]
            ],
            texttemplate="%{text}",
            textfont={"size": 18}
        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        title="Tuned Random Forest - Confusion Matrix"
    )

    st.plotly_chart(fig, width="stretch")

    st.caption(
        "Rows represent actual classes and columns represent predicted classes."
    )

    st.divider()

    # Feature Importance
    st.markdown("### Top Features Influencing Predictions")

    feature_data = pd.DataFrame({
        "Feature": [
            "City Development Index",
            "Company Size",
            "City 21",
            "Training Hours",
            "Experience"
        ],
        "Importance": [
            0.186165,
            0.113131,
            0.092347,
            0.091719,
            0.085355
        ]
    })

    feature_data = feature_data.sort_values(
        "Importance",
        ascending=True
    )

    fig = px.bar(
        feature_data,
        x="Importance",
        y="Feature",
        orientation="h",
        text_auto=".3f",
        title="Top 5 Feature Importances",
        template="plotly_dark",
        color="Importance",
        color_continuous_scale="Reds"
    )

    fig.update_layout(height=400)

    st.plotly_chart(fig, width="stretch")

    st.divider()

    # Evaluation Summary
    st.markdown("### Model Evaluation Summary")

    st.info(
        """
        **Selected Model:** Tuned Random Forest

        **Cross-validation F1 Score:** 62.94%

        **Key Observation:** The model achieved 77.28% recall
        on the reported holdout test evaluation.

        Feature importance indicates model influence, not causation.
        These results are predictive insights, not proof of why
        candidates want to change jobs.
        """
    )
