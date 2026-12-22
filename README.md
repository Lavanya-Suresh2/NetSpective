# NetSpective – Intelligent Network Behavior Analysis and Intrusion Detection

### Sprint 2 – AI-Based Network Intrusion Detection and Cyberattack Classification System

**[🚀 Live Streamlit Dashboard](https://netspective-ax4gqck55afjxjeybbfwzm.streamlit.app/)**

**Domain:** Cybersecurity

---

## Quick Navigation

[Project Overview](#1-project-overview) · [Problem Statement](#2-problem-statement) · [Objectives](#3-project-objectives) · [Dataset](#4-dataset-description) · [Tools & Technologies](#5-tools-and-technologies) · [EDA](#6-exploratory-data-analysis) · [Preprocessing](#7-data-preprocessing) · [Model Development](#8-model-development-and-evaluation) · [Anomaly Detection](#9-anomaly-detection--isolation-forest) · [Streamlit Dashboard](#10-netspective-streamlit-dashboard) · [Project Structure](#11-project-structure) · [Installation](#12-installation-and-execution) · [Key Results](#13-key-results) · [Future Enhancements](#14-future-enhancements) · [Author](#15-author)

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
<img width="692" height="522" alt="dataset_distribution" src="https://github.com/user-attachments/assets/5513f0d1-5e1d-41c5-a4e5-db16738fc79d" />



**6.2 Attack Distribution**

<img width="1421" height="672" alt="attack_distribution" src="https://github.com/user-attachments/assets/1fc69b05-e316-4077-a828-2816f56c0405" />


**6.3 Network Feature Distribution**

<img width="931" height="712" alt="distribution_selected_network" src="https://github.com/user-attachments/assets/b502a963-d77d-46ad-92c9-55d5ad902cee" />


**6.4 Correlation Heatmap**

<img width="1132" height="787" alt="correlation_heat_map" src="https://github.com/user-attachments/assets/4a3e4366-868e-42a0-ae42-d7ac64274a9b" />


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

<img width="922" height="426" alt="accuracy_comparison" src="https://github.com/user-attachments/assets/cf9ff30b-c3f3-4590-b9f8-1675a60a427a" />


**8.3 Model F1-Score Comparison**

<img width="892" height="412" alt="f1score_comparison" src="https://github.com/user-attachments/assets/06808ac4-6510-432e-8385-2ed68b1dcfda" />



**8.4 Confusion Matrix**

<img width="927" height="745" alt="confusion_matrix_xgboost" src="https://github.com/user-attachments/assets/4eb82146-426d-45e4-a6a3-cb129c988fcb" />



**8.5 XGBoost Feature Importance**

<img width="952" height="582" alt="features_xgboost" src="https://github.com/user-attachments/assets/90e936b4-1eff-4b34-b565-284be4211f26" />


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

<img width="650" height="410" alt="anomaly_detection" src="https://github.com/user-attachments/assets/9d82e5a3-c69c-489d-8080-bf22ced9f3a5" />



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

<img width="1896" height="672" alt="netspective_overview" src="https://github.com/user-attachments/assets/5b50044c-d0e0-4fe9-9051-784e2172cf35" />


**10.2 Model Performance**

<img width="1656" height="667" alt="model_performance" src="https://github.com/user-attachments/assets/0480f305-9b30-4d71-8ddd-0fcfde3523e3" />


**10.3 Attack Insights**

<img width="1711" height="712" alt="attack_insights" src="https://github.com/user-attachments/assets/ede377fe-4ba0-434c-baa4-82db8863f99e" />


**10.4 Prediction Centre**

<img width="1771" height="660" alt="prediction_centre" src="https://github.com/user-attachments/assets/2fa8e092-5abc-4383-8e27-5618fa361a27" />


**10.5 About Project**

<img width="1616" height="680" alt="about_project" src="https://github.com/user-attachments/assets/c5d3db67-fe52-4cc0-b55d-1d6d704a5b0f" />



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

* **Name:** Lavanya Suresh
* **Student ID:** 
  AF05309269	
* **Organization:** Anudip Foundation
* **Course:** AIML
* **Batch Code:** ANP-D7444
