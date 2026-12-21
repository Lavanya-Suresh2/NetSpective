# NetSpective – Intelligent Network Behavior Analysis and Intrusion Detection

### Sprint 2 – AI-Based Network Intrusion Detection and Cyberattack Classification System

**Domain:** Cybersecurity

---

## 1. Project Overview

NetSpective is a network intrusion detection and cyberattack classification project developed using the CIC-IDS2017 dataset. It analyzes network traffic patterns and uses Machine Learning and Deep Learning techniques to identify benign and malicious activities and classify different cyberattacks.

The project includes Exploratory Data Analysis (EDA), data preprocessing, model development, performance evaluation, anomaly detection, and an interactive Streamlit dashboard.

## 2. Problem Statement

Computer networks are increasingly exposed to cyber threats such as DoS, DDoS, Brute Force, and Web-based attacks. Identifying these threats within large volumes of network traffic is challenging.

NetSpective aims to develop a data-driven system that analyzes network traffic, detects potentially malicious activities, and classifies different categories of cyberattacks using Machine Learning techniques.

## 3. Project Objectives

- Analyze network traffic using the CIC-IDS2017 dataset.
- Perform Exploratory Data Analysis to identify traffic patterns.
- Clean and preprocess network traffic records.
- Develop and compare multiple Machine Learning and Deep Learning models.
- Explore anomaly detection using Isolation Forest.
- Build an interactive Streamlit dashboard for predictions and visualization.

## 4. Dataset Description

**Dataset:** CIC-IDS2017  
**Source:** [Hugging Face – CIC-IDS2017](https://huggingface.co/datasets/c01dsnap/CIC-IDS2017)

| Dataset Details | Information |
|---|---|
| Original Records | 2,830,743 |
| Total Columns | 79 |
| Input Features | 78 |
| Target Column | Label |
| Data Format | CSV |
| Classes | 15 (BENIGN + 14 attack categories) |

The dataset contains normal network traffic and different cyberattack categories collected across five working days.

## 5. Tools and Technologies

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Development Environment | Jupyter Notebook, VS Code |
| Data Processing | Dask, Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn, XGBoost |
| Deep Learning | TensorFlow, Keras |
| Anomaly Detection | Isolation Forest |
| Dashboard | Streamlit, Plotly |
| Model Storage | Joblib |

## 6. Exploratory Data Analysis

EDA was performed to understand the distribution and characteristics of benign and malicious network traffic.

Key analysis:
- Benign vs. malicious traffic distribution.
- Distribution of individual attack categories.
- Network feature distributions.
- Correlation analysis between selected features.

### EDA Visualizations

**6.1 Dataset Distribution**

[Insert Dataset Distribution Image Here]


**6.2 Attack Distribution**

[Insert Attack Distribution Image Here]


**6.3 Network Feature Distribution**

[Insert Network Feature Distribution Image Here]


**6.4 Correlation Heatmap**

[Insert Correlation Heatmap Image Here]


## 7. Data Preprocessing

The original dataset contained 2,830,743 records and 79 columns.

The following preprocessing steps were performed:

1. Removed unnecessary whitespace from column names and labels.
2. Removed duplicate records.
3. Handled infinite and invalid values.
4. Replaced missing values using median imputation.
5. Encoded target labels using LabelEncoder.
6. Applied StandardScaler for feature scaling.
7. Used class weights where required to address class imbalance.

**Final cleaned dataset:** 2,584,554 records.

A stratified sample of 114,321 records was selected for model development.

| Dataset Split | Records |
|---|---:|
| Training Set (80%) | 91,456 |
| Testing Set (20%) | 22,865 |

## 8. Model Development and Evaluation

Five approaches were implemented and evaluated for network intrusion detection and classification.

| Model | Accuracy | Macro F1-Score |
|---|---:|---:|
| Logistic Regression | 95.04% | 76.00% |
| Random Forest | 99.14% | 91.61% |
| XGBoost | 99.31% | 92.76% |
| Artificial Neural Network (ANN) | 95.71% | 81.56% |
| **Optimized XGBoost** | **99.34%** | **93.57%** |

### 8.1 Optimized XGBoost

RandomizedSearchCV was used to optimize the XGBoost model.

**Selected parameters:**

- `n_estimators`: 200
- `max_depth`: 6
- `learning_rate`: 0.2
- `subsample`: 0.8

The optimized XGBoost model achieved the highest accuracy and macro F1-score among the evaluated classification models.

### Model Comparison Visualizations

**8.2 Model Accuracy Comparison**

[Insert Model Accuracy Comparison Image Here]


**8.3 Model F1-Score Comparison**

[Insert Model F1-Score Comparison Image Here]


**8.4 Confusion Matrix**

[Insert Confusion Matrix Image Here]


**8.5 XGBoost Feature Importance**

[Insert Feature Importance Image Here]


## 9. Anomaly Detection – Isolation Forest

Isolation Forest was explored as an unsupervised anomaly detection technique.

- Trained using benign training records.
- Evaluated on 22,865 test records.
- Identified 1,322 records as anomalies.

| Metric | Result |
|---|---:|
| Accuracy | 22.99% |
| Precision | 97.50% |
| Recall | 6.83% |
| F1-Score | 12.77% |

The model achieved high anomaly precision but low recall, indicating that it identified relatively few of the malicious records.

**Anomaly Detection Visualization**

[Insert Anomaly Detection Image Here]


## 10. NetSpective Streamlit Dashboard

An interactive Streamlit dashboard was developed to demonstrate the project results and model predictions.

**Dashboard Features:**

- **Overview:** Displays the project summary and key metrics.
- **Model Performance:** Compares the performance of different models.
- **Attack Insights:** Presents network attack categories and related analysis.
- **Prediction Centre:** Accepts network traffic data for model predictions.
- **About Project:** Displays project information and details.

### Dashboard Screenshots

**10.1 Overview**

[Insert NetSpective Overview Screenshot Here]


**10.2 Model Performance**

[Insert Model Performance Screenshot Here]


**10.3 Attack Insights**

[Insert Attack Insights Screenshot Here]


**10.4 Prediction Centre**

[Insert Prediction Centre Screenshot Here]


**10.5 About Project**

[Insert About Project Screenshot Here]


## 11. Project Structure

```text
NetSpective/
│
├── dataset/
│   ├── README.md
│   └── dataset_source.txt
│
├── notebooks/
│   └── Netspective Sprint 2_Lavanya.ipynb
│
├── images/
│   ├── eda_visualizations/
│   ├── model_comparison/
│   └── dashboard_screenshots/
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

## 12. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd NetSpective
```

### Step 3: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Dashboard

```bash
cd dashboard
python -m streamlit run dashboard.py
```

The dashboard will open in your browser.

## 13. Key Results

- Processed approximately 2.83 million original network traffic records.
- Prepared a cleaned dataset containing 2,584,554 records.
- Analyzed 15 traffic classes.
- Developed and evaluated multiple classification models.
- Achieved **99.34% accuracy** and **93.57% macro F1-score** using optimized XGBoost.
- Explored anomaly detection using Isolation Forest.
- Developed an interactive Streamlit dashboard for network traffic predictions and analysis.

## 14. Future Enhancements

- Integrate real-time network traffic monitoring.
- Explore improved anomaly detection techniques.
- Evaluate the models on additional network traffic datasets.
- Enhance dashboard functionality and prediction capabilities.

## 15. Author

**Lavanya Suresh**

- **Organization:** Anudip Foundation
- **Course:** Artificial Intelligence and Machine Learning (AIML)
- **Batch Code:** ANP-D7444

---

*This project was developed as part of the Anudip Foundation AIML Sprint 2 program.*
