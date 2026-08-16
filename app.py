import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Machine Learning Classification Models",
    layout="wide"
)

st.title("Machine Learning Classification Models")

st.write(
    "Assignment 2 - Model Comparison and Prediction"
)

model_paths = {
    "Logistic Regression":
        "saved_models/linear_diagnostic_engine.pkl",

    "Decision Tree":
        "saved_models/hierarchical_decision_engine.pkl",

    "KNN":
        "saved_models/neighborhood_similarity_engine.pkl",

    "Naive Bayes":
        "saved_models/probabilistic_diagnostic_engine.pkl",

    "Random Forest":
        "saved_models/ensemble_forest_engine.pkl"
}

selected_model = st.selectbox(
    "Select a Model",
    list(model_paths.keys())
)

model = joblib.load(
    model_paths[selected_model]
)

uploaded_file = st.file_uploader(
    "Upload Test Data CSV",
    type=["csv"]
)

try:
    performance_report = pd.read_csv(
        "model_performance_report.csv"
    )

    st.subheader("Model Performance Report")
    st.dataframe(performance_report)

except:
    st.warning(
        "model_performance_report.csv not found."
    )

if uploaded_file is not None:

    data = pd.read_csv(
        uploaded_file
    )

    st.subheader("Uploaded Data")

    st.dataframe(
        data.head()
    )

    if st.button("Run Prediction"):

        prediction_input = data.copy()

        if "diagnosis_label" in prediction_input.columns:
            prediction_input = prediction_input.drop(
                columns=["diagnosis_label"]
            )

        predictions = model.predict(
            prediction_input
        )

        result = data.copy()

        result["Prediction"] = predictions

        st.subheader("Prediction Results")

        st.dataframe(result)

        csv_download = result.to_csv(
            index=False
        )

        st.download_button(
            label="Download Prediction Results",
            data=csv_download,
            file_name="prediction_results.csv",
            mime="text/csv"
        )