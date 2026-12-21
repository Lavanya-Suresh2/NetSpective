# Importing required libraries

import streamlit as st
import pandas as pd
import numpy as np
import joblib
# Loading the saved machine learning files

model = joblib.load("optimized_xgboost_model.pkl")

label_encoder = joblib.load("label_encoder.pkl")

feature_names = joblib.load("feature_names.pkl")

model_performance = pd.read_csv("model_performance.csv")

print("All model files loaded successfully!")
# Setting up the Streamlit page

st.set_page_config(
    page_title="NetSpective",
    page_icon="🛡️",
    layout="wide"
)

# Dashboard Title

st.title("🛡️ NetSpective")

st.subheader("AI-Based Network Intrusion Detection System")

st.write(
    "NetSpective uses Machine Learning and Deep Learning "
    "techniques to analyze network traffic and identify "
    "potential cyberattacks."
)

st.info(
    "Upload a network traffic CSV file to predict whether "
    "the traffic is Benign or belongs to a specific attack category."
)
# CSV File Upload Section

st.header("📂 Upload Network Traffic Data")

uploaded_file = st.file_uploader(
    "Choose a network traffic CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    input_data = pd.read_csv(uploaded_file)

    st.success("CSV file uploaded successfully!")

    st.write("Uploaded Dataset Preview")

    st.dataframe(input_data.head())
    # Validating the uploaded dataset

    input_data.columns = input_data.columns.str.strip()

    missing_features = [
        column for column in feature_names
        if column not in input_data.columns
    ]

    if missing_features:

        st.error("Uploaded dataset is missing required features.")

        st.write("Missing Features:", missing_features)

    else:

        st.success("Dataset validation completed successfully!")
            # Preparing data for prediction

        input_features = input_data[feature_names].copy()

        # Converting feature columns into numeric values

        input_features = input_features.apply(
            pd.to_numeric, errors="coerce"
        )

        # Handling infinite and missing values

        input_features = input_features.replace(
            [np.inf, -np.inf], np.nan
        )

        if input_features.isnull().values.any():

            st.error(
                "The uploaded dataset contains missing or invalid values. "
                "Please clean the dataset and upload it again."
            )

        else:

            st.success("Data preparation completed successfully!")
            # Predicting network traffic categories

            predictions = model.predict(input_features)

            # Converting numerical predictions into attack names

            predicted_labels = label_encoder.inverse_transform(
                predictions.astype(int)
            )

            # Adding predictions to the uploaded dataset

            input_data["Predicted Label"] = predicted_labels

            st.success("Network traffic prediction completed!")

            st.write("Prediction Results")

            st.dataframe(input_data.head(10))
            # Generating traffic classification summary

            benign_count = (
                input_data["Predicted Label"] == "BENIGN"
            ).sum()

            malicious_count = len(input_data) - benign_count

            total_records = len(input_data)

            st.header("📊 Network Traffic Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Records", total_records)

            col2.metric("Benign Traffic", benign_count)

            col3.metric("Malicious Traffic", malicious_count)
            # Analyzing attack category distribution

            st.header("📈 Attack Category Distribution")

            attack_counts = (
                input_data["Predicted Label"]
                .value_counts()
                .reset_index()
            )

            attack_counts.columns = ["Attack Category", "Count"]

            st.bar_chart(
                attack_counts,
                x="Attack Category",
                y="Count"
            )
            # Downloading prediction results

            st.header("📥 Download Prediction Results")

            csv_output = input_data.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Prediction Report",
                data=csv_output,
                file_name="NetSpective_Predictions.csv",
                mime="text/csv"
            )
# Model Performance Comparison

st.header("🏆 Model Performance Comparison")

st.write(
    "The following table compares the performance "
    "of the five trained machine learning and "
    "deep learning models."
)

# Displaying model performance

st.dataframe(
    model_performance,
    use_container_width=True
)

# Displaying accuracy comparison

st.subheader("Model Accuracy Comparison")

st.bar_chart(
    model_performance,
    x="Model",
    y="Accuracy"
)

# Displaying Macro F1-score comparison

st.subheader("Model Macro F1-Score Comparison")

st.bar_chart(
    model_performance,
    x="Model",
    y="Macro F1-Score"
)