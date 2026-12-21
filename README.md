# NetSpective – Intelligent Network Behavior Analysis and Intrusion Detection

## Project Overview

NetSpective is a machine learning-based network behavior analysis and intrusion detection project developed as part of the Anudip Foundation AIML Sprint 2 program.

The project analyzes network traffic data to identify normal and malicious activities. It uses machine learning classification models to detect different types of network attacks and compares their performance to select an effective model.

An interactive Streamlit dashboard is also developed to visualize network traffic patterns, compare model performance, explore attack insights, and predict network traffic behavior using uploaded data.

---

## Problem Statement

With the increasing use of digital networks, cybersecurity threats such as Denial of Service (DoS), Distributed Denial of Service (DDoS), Port Scanning, and Web Attacks have become major concerns.

Identifying malicious network activities accurately is essential for improving network security.

NetSpective aims to analyze network traffic patterns and classify network activities as benign or malicious using machine learning techniques.

---

## Project Objectives

- Analyze network traffic data and identify patterns.
- Perform data cleaning and preprocessing.
- Explore benign and malicious network activities through EDA.
- Build and evaluate multiple machine learning models.
- Optimize the best-performing classification model.
- Apply anomaly detection using Isolation Forest.
- Develop an interactive Streamlit dashboard.
- Enable predictions using uploaded network traffic data.

---

## Dataset Information

**Dataset:** CIC-IDS2017

**Source:** Canadian Institute for Cybersecurity – CIC-IDS2017 dataset, accessed through Hugging Face.

**Dataset link:**  
https://huggingface.co/datasets/c01dsnap/CIC-IDS2017

The dataset contains network traffic records representing benign activities and different types of cyberattacks.

### Dataset Summary

| Description | Records |
|---|---:|
| Original dataset | Approximately 2.83 million |
| Records after duplicate removal | 2,584,554 |
| Features used for model training | 78 |
| Machine learning sample | 114,321 |
| Training records | 91,456 |
| Testing records | 22,865 |

The original dataset contains approximately 79 columns, including the target label. The machine learning dataset uses 78 input features.

**Note:** The complete original dataset is not included in this repository. Refer to the dataset source above to obtain it.

---

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Processing | Dask |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Model Optimization | XGBoost |
| Deep Learning | TensorFlow, Keras |
| Anomaly Detection | Isolation Forest |
| Model Storage | Joblib |
| Dashboard | Streamlit |
| Development Tools | Jupyter Notebook, Anaconda, VS Code |
| Version Control | Git, GitHub |

---

## Project Workflow

1. Dataset collection
2. Data loading and inspection
3. Data cleaning and preprocessing
4. Exploratory Data Analysis (EDA)
5. Feature preparation
6. Train-test splitting
7. Machine learning model development
8. Model evaluation and comparison
9. XGBoost hyperparameter optimization
10. Anomaly detection using Isolation Forest
11. Model artifact saving
12. Streamlit dashboard development

---

## Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the structure, distribution, and characteristics of the network traffic dataset.

The analysis includes:

- Dataset distribution
- Benign and malicious traffic distribution
- Attack type distribution
- Correlation analysis
- Selected network feature distributions

### EDA Visualizations

#### 1. Dataset Distribution

<!-- Upload: dataset_distribution.png to images/eda_visualizations/ -->

![Dataset Distribution](images/eda_visualizations/dataset_distribution.png)

#### 2. Attack Distribution

<!-- Upload: attack_distribution.png to images/eda_visualizations/ -->

![Attack Distribution](images/eda_visualizations/attack_distribution.png)

#### 3. Correlation Heatmap

<!-- Upload: correlation_heatmap.png to images/eda_visualizations/ -->

![Correlation Heatmap](images/eda_visualizations/correlation_heatmap.png)

#### 4. Distribution of Selected Network Features

<!-- Upload: distribution_selected_network.png to images/eda_visualizations/ -->

![Distribution of Selected Network Features](images/eda_visualizations/distribution_selected_network.png)

---

## Machine Learning Models

Multiple machine learning models were implemented and evaluated to identify the most effective model for network traffic classification.

The models developed include:

1. Logistic Regression
2. Random Forest
3. XGBoost
4. Artificial Neural Network (ANN)
5. Optimized XGBoost

### Model Performance Comparison

| Model | Accuracy | Macro F1-Score |
|---|---:|---:|
| Logistic Regression | 95.04% | 76.00% |
| Random Forest | 99.14% | 91.61% |
| XGBoost | 99.31% | 92.76% |
| Artificial Neural Network | 95.71% | 81.56% |
| Optimized XGBoost | **99.34%** | **93.57%** |

### Model Comparison Visualizations

#### 1. Accuracy Comparison

<!-- Upload: accuracy_comparison.png to images/model_comparison/ -->

![Accuracy Comparison](images/model_comparison/accuracy_comparison.png)

#### 2. Macro F1-Score Comparison

<!-- Upload: f1_score_comparison.png to images/model_comparison/ -->

![F1 Score Comparison](images/model_comparison/f1_score_comparison.png)

#### 3. Confusion Matrix

<!-- Upload: confusion_matrix.png to images/model_comparison/ -->

![Confusion Matrix](images/model_comparison/confusion_matrix.png)

#### 4. XGBoost Model Results

<!-- Upload: xgboost.png to images/model_comparison/ -->

![XGBoost Results](images/model_comparison/xgboost.png)

#### 5. Feature Importance – XGBoost

<!-- Upload: features_xgboost.png to images/model_comparison/ -->

![XGBoost Feature Importance](images/model_comparison/features_xgboost.png)

#### 6. Model Performance Comparison

<!-- Upload: performance_comparison.png to images/model_comparison/ -->

![Model Performance Comparison](images/model_comparison/performance_comparison.png)

---

## Optimized XGBoost Model

Among the evaluated classification models, Optimized XGBoost achieved the best overall performance on the held-out test sample.

### Optimization Parameters

| Parameter | Value |
|---|---:|
| Subsample | 0.8 |
| Number of Estimators | 200 |
| Maximum Depth | 6 |
| Learning Rate | 0.2 |

### Final Performance

- Accuracy: **99.34%**
- Macro F1-Score: **93.57%**

The optimized XGBoost model was selected for the dashboard prediction functionality.

---

## Anomaly Detection

Isolation Forest was implemented as an additional unsupervised anomaly detection approach.

The model was trained using benign network traffic to identify unusual patterns in the test data.

### Anomaly Detection Results

- Benign training records: 16,001
- Test records evaluated: 22,865
- Detected anomalies: 1,322
- F1-Score: 0.1277

### Anomaly Detection Visualization

<!-- Upload: anomaly_detection.png to images/model_comparison/ -->

![Anomaly Detection](images/model_comparison/anomaly_detection.png)

---

## Streamlit Dashboard

An interactive Streamlit dashboard was developed to present the project results in an accessible and user-friendly format.

The dashboard contains the following pages:

### 1. Overview

Provides a summary of the NetSpective project and key network traffic information.

<!-- Upload: netspective_overview.png to images/dashboard_screenshots/ -->

![NetSpective Overview](images/dashboard_screenshots/netspective_overview.png)

### 2. Model Performance

Displays model evaluation metrics and performance comparisons.

<!-- Upload: model_performance.png to images/dashboard_screenshots/ -->

![Model Performance](images/dashboard_screenshots/model_performance.png)

### 3. Attack Insights

Provides insights into different network attack categories and traffic patterns.

<!-- Upload: attack_insights.png to images/dashboard_screenshots/ -->

![Attack Insights](images/dashboard_screenshots/attack_insights.png)

### 4. Prediction Centre

Allows users to upload network traffic data and obtain predictions using the trained classification model.

<!-- Upload: prediction_centre.png to images/dashboard_screenshots/ -->

![Prediction Centre](images/dashboard_screenshots/prediction_centre.png)

### 5. About Project

Displays project information, objectives, and details about the technologies used.

<!-- Upload: about_project.png to images/dashboard_screenshots/ -->

![About Project](images/dashboard_screenshots/about_project.png)

---

## Project Structure

```text
NetSpective/
│
├── dataset/
│   ├── README.md
│   └── dataset_source.txt
│
├── notebooks/
│   └── NetSpective_Project.ipynb
│
├── images/
│   ├── eda_visualizations/
│   │   ├── dataset_distribution.png
│   │   ├── attack_distribution.png
│   │   ├── correlation_heatmap.png
│   │   └── distribution_selected_network.png
│   │
│   ├── model_comparison/
│   │   ├── accuracy_comparison.png
│   │   ├── anomaly_detection.png
│   │   ├── confusion_matrix.png
│   │   ├── xgboost.png
│   │   ├── f1_score_comparison.png
│   │   ├── features_xgboost.png
│   │   └── performance_comparison.png
│   │
│   └── dashboard_screenshots/
│       ├── netspective_overview.png
│       ├── model_performance.png
│       ├── attack_insights.png
│       ├── prediction_centre.png
│       └── about_project.png
│
├── model/
│   ├── optimized_xgboost_model.pkl
│   ├── label_encoder.pkl
│   └── feature_names.pkl
│
├── results/
│   └── model_performance.xlsx
│
├── dashboard/
│   ├── app.py
│   └── dashboard.py
│
├── README.md
└── requirements.txt
```

*Note: The notebook filename and dashboard folder contents should be updated in this structure if your actual filenames differ. Include any additional configuration files or folders that your dashboard requires.*

---

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/NetSpective.git
```

### 2. Navigate to the Project Folder

```bash
cd NetSpective
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Dashboard

```bash
cd dashboard
python -m streamlit run dashboard.py
```

The dashboard will open in your default browser.

**Important:** Keep the `model` and `results` folders in their original locations. The dashboard code should use the corresponding paths to load the saved model artifacts and performance results.

---

## Model Artifacts

The following trained model files are included in the `model/` directory:

| File | Description |
|---|---|
| optimized_xgboost_model.pkl | Optimized XGBoost classification model |
| label_encoder.pkl | Encodes and decodes target labels |
| feature_names.pkl | Stores the model input feature names |

The `results/` directory contains the model performance report.

---

## Key Results

- Processed approximately 2.58 million records after duplicate removal.
- Performed exploratory analysis of network traffic patterns.
- Developed and compared multiple machine learning models.
- Achieved 99.34% accuracy and 93.57% Macro F1-Score with Optimized XGBoost on the held-out test sample.
- Implemented Isolation Forest for anomaly detection.
- Developed an interactive Streamlit dashboard.
- Enabled network traffic prediction through file uploads.

---

## Future Enhancements

- Evaluate the model on additional and more recent network traffic datasets.
- Improve the detection of less frequent attack categories.
- Explore real-time network traffic monitoring.
- Enhance anomaly detection performance.
- Extend the dashboard with additional security insights.

---

## Conclusion

NetSpective demonstrates how data analysis and machine learning can be applied to network behavior analysis and intrusion detection.

By combining exploratory data analysis, classification models, anomaly detection, and an interactive Streamlit dashboard, the project provides a structured approach to identifying and understanding different network traffic activities.

The project also demonstrates the practical application of machine learning techniques in the cybersecurity domain.

---

## Disclaimer

This project was developed for educational and academic purposes as part of the Anudip Foundation AIML Sprint 2 program. The model results are based on the selected CIC-IDS2017 dataset and experimental evaluation. They should not be considered a guarantee of performance in real-world production network environments.

---

**Project:** NetSpective – Intelligent Network Behavior Analysis and Intrusion Detection  
**Domain:** Artificial Intelligence, Machine Learning and Cybersecurity  
**Program:** Anudip Foundation – AIML Sprint 2
