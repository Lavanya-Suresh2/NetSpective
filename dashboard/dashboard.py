import os
import pickle
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="NetSpective | Network Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#0D1B35"
PANEL = "#142746"
CYAN = "#36C5F0"
GREEN = "#39D6A0"
RED = "#FF657A"
MUTED = "#9FB2CC"

st.markdown("""
<style>
    .stApp { background: #081426; color: #EAF2FF; }
    [data-testid="stSidebar"] { background: #0D1B35; border-right: 1px solid #243A5A; }
    [data-testid="stSidebar"] * { color: #EAF2FF; }
    .block-container { padding-top: 1.6rem; padding-bottom: 2.5rem; }
    h1, h2, h3 { color: #F4F8FF !important; }
    p, label, .stMarkdown { color: #D5E1F2; }
    div[data-testid="stMetric"] {
        background: #142746; border: 1px solid #294363;
        padding: 18px 18px 14px; border-radius: 14px;
    }
    div[data-testid="stMetricLabel"] { color: #AFC2DA !important; }
    div[data-testid="stMetricValue"] { color: #F4F8FF !important; }
    .hero {
        padding: 24px 26px; border-radius: 18px;
        background: linear-gradient(115deg, #142746, #10213B);
        border: 1px solid #294363; margin-bottom: 20px;
    }
    .eyebrow { color: #36C5F0; font-size: 0.82rem; font-weight: 700; letter-spacing: 0.12em; }
    .small-note { color: #9FB2CC; font-size: 0.88rem; }
    .pill {
        display:inline-block; padding:5px 10px; margin:3px;
        border-radius:20px; background:#1D3859; color:#BDEEFF;
        font-size:0.8rem; border:1px solid #315579;
    }
    .stButton>button, .stDownloadButton>button {
        background:#167DA6; color:white; border:0; border-radius:9px;
    }
    .stButton>button:hover, .stDownloadButton>button:hover { background:#209BCB; color:white; }
    hr { border-color: #294363; }
    /* Improve visibility of all main content */
.stApp p,
.stApp li,
.stApp span,
.stApp label,
.stApp .stMarkdown {
    color: #EAF2FF !important;
}

/* Improve visibility of headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #FFFFFF !important;
}

/* Improve visibility of captions and help text */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #B8CBE3 !important;
}

/* Improve text inside input fields */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    color: #FFFFFF !important;
    background-color: #142746 !important;
}

/* Improve dataframe and table readability */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    color: #FFFFFF !important;
}
/* Make Plotly chart text visible */
.js-plotly-plot .plotly text {
    fill: #EAF2FF !important;
}

/* Improve chart axis labels and titles */
.js-plotly-plot .gtitle,
.js-plotly-plot .xtitle,
.js-plotly-plot .ytitle {
    fill: #FFFFFF !important;
}

/* Improve chart legends */
.js-plotly-plot .legend text {
    fill: #EAF2FF !important;
}

/* Improve chart hover labels */
.js-plotly-plot .hovertext text {
    fill: #FFFFFF !important;
}

/* Improve Streamlit dataframe text */
[data-testid="stDataFrame"] *,
[data-testid="stTable"] * {
    color: #EAF2FF !important;
}

/* Improve captions */
[data-testid="stCaptionContainer"] * {
    color: #B8CBE3 !important;
}
</style>
</style>
""", unsafe_allow_html=True)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "optimized_xgboost_model.pkl"
ENCODER_PATH = BASE_DIR / "model" / "label_encoder.pkl"
FEATURES_PATH = BASE_DIR / "model" / "feature_names.pkl"
PERFORMANCE_PATH = BASE_DIR / "results" / "model_performance.xlsx"

@st.cache_resource
def load_artifacts():
    missing = [f for f in [MODEL_PATH, ENCODER_PATH, FEATURES_PATH] if not os.path.exists(f)]
    if missing:
        return None, None, None, missing
    model = joblib.load(MODEL_PATH)
    encoder = joblib.load(ENCODER_PATH)
    with open(FEATURES_PATH, "rb") as f:
        features = pickle.load(f)
    return model, encoder, list(features), []

def heading(title, subtitle=None):
    st.title(title)
    if subtitle:
        st.caption(subtitle)

def show_hero():
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">NETWORK SECURITY • INTELLIGENCE CONSOLE</div>
      <h1 style="margin:8px 0 4px;">NetSpective</h1>
      <div style="font-size:1.08rem;color:#C5D7ED;">Intelligent Network Behavior Analysis and Intrusion Detection</div>
      <div style="margin-top:14px;">
        <span class="pill">CIC-IDS2017</span>
        <span class="pill">15 traffic classes</span>
        <span class="pill">Optimized XGBoost</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🛡️ NetSpective")
    st.caption("Network Intelligence Platform")
    st.markdown("---")
    page = st.radio(
        "NAVIGATION",
        ["Overview", "Model Performance", "Attack Insights", "Prediction Centre", "About"],
        label_visibility="visible",
    )
    st.markdown("---")
    st.caption("Sprint 2 • AIML Project")
    st.caption("Dataset: CIC-IDS2017")

if page == "Overview":
    show_hero()
    heading("Security overview", "A summary of the dataset and the selected intrusion-detection model.")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Original records", "2.83M")
    c2.metric("Cleaned records", "2.58M")
    c3.metric("Input features", "78")
    c4.metric("Traffic classes", "15")
    st.markdown("")
    left, right = st.columns([1.25, 1])
    with left:
        st.subheader("Selected model")
        st.metric("Optimized XGBoost accuracy", "99.34%")
        st.metric("Macro F1-score", "93.57%")
        st.write("The optimized XGBoost classifier was selected based on its overall test performance and macro F1-score.")
    with right:
        st.subheader("Dataset composition")
        comp = pd.DataFrame({"Traffic type": ["BENIGN", "Malicious"], "Share (%)": [83.49, 16.51]})
        fig = px.pie(comp, names="Traffic type", values="Share (%)", hole=0.62,
                     color="Traffic type", color_discrete_map={"BENIGN": CYAN, "Malicious": RED})
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=20,b=10,l=10,r=10),
                          legend_title_text="")
        st.plotly_chart(fig, use_container_width=True)
    st.info("The overview shows project-level dataset and evaluation results. Upload a traffic-flow CSV in Prediction Centre to generate predictions for new records.")

elif page == "Model Performance":
    heading("Model performance", "Test-set evaluation results recorded during Sprint 2.")
    performance = pd.DataFrame({
        "Model": ["Logistic Regression", "Random Forest", "XGBoost", "ANN", "Optimized XGBoost"],
        "Accuracy (%)": [95.04, 99.14, 99.31, 95.71, 99.34],
        "Macro F1-score (%)": [76.00, 91.61, 92.76, 81.56, 93.57],
    })
    a, b = st.columns(2)
    with a:
        fig = px.bar(performance, x="Model", y="Accuracy (%)", title="Model accuracy comparison",
                     text="Accuracy (%)", color="Model")
        fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", showlegend=False,
                          yaxis_range=[70, 105], xaxis_tickangle=-25, margin=dict(t=55,b=80))
        st.plotly_chart(fig, use_container_width=True)
    with b:
        fig = px.bar(performance, x="Model", y="Macro F1-score (%)", title="Macro F1-score comparison",
                     text="Macro F1-score (%)", color="Model")
        fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", showlegend=False,
                          yaxis_range=[0, 105], xaxis_tickangle=-25, margin=dict(t=55,b=80))
        st.plotly_chart(fig, use_container_width=True)
    st.dataframe(performance, use_container_width=True, hide_index=True)
    st.caption("Values reflect the project evaluation results supplied for this dashboard.")

elif page == "Attack Insights":
    heading("Attack insights", "Explore the traffic categories represented in the CIC-IDS2017 project.")
    st.markdown("### Overall traffic balance")
    traffic = pd.DataFrame({
        "Traffic category": ["BENIGN", "Malicious"],
        "Percentage": [83.49, 16.51]
    })
    fig = px.bar(traffic, x="Traffic category", y="Percentage", text="Percentage",
                 color="Traffic category",
                 color_discrete_map={"BENIGN": CYAN, "Malicious": RED})
    fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", showlegend=False,
                      yaxis_title="Share of cleaned dataset (%)", margin=dict(t=20,b=20))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("### Prominent traffic classes")
    classes = pd.DataFrame({
        "Class": ["BENIGN", "DoS Hulk", "DDoS", "PortScan", "Other attack classes"],
        "Share (%)": [83.49, 6.72, 4.95, 3.51, 1.33]
    })
    fig = px.bar(classes, x="Class", y="Share (%)", text="Share (%)",
                 color="Class", color_discrete_sequence=[CYAN, RED, "#F5B942", "#9B8AFB", "#4C789F"])
    fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", showlegend=False,
                      yaxis_title="Share of cleaned dataset (%)", margin=dict(t=20,b=20))
    st.plotly_chart(fig, use_container_width=True)
    st.caption("The 'Other attack classes' percentage is the remainder after the four supplied class shares; displayed values are rounded.")

elif page == "Prediction Centre":
    heading("Prediction centre", "Upload a network-flow CSV containing the 78 model input features.")
    model, encoder, features, missing = load_artifacts()
    if missing:
        st.error("Model files are missing from this folder: " + ", ".join(missing))
        st.write("Place the three model artifact files beside dashboard.py, then restart the app.")
    else:
        st.success("Model artifacts loaded.")
        uploaded = st.file_uploader("Upload network traffic CSV", type=["csv"])
        st.caption("Your file should contain the same 78 feature columns used during model training. An optional Label column will be ignored.")
        if uploaded is not None:
            try:
                data = pd.read_csv(uploaded)
                data.columns = data.columns.astype(str).str.strip()
                if "Label" in data.columns:
                    data = data.drop(columns=["Label"])
                missing_features = [col for col in features if col not in data.columns]
                extra_features = [col for col in data.columns if col not in features]
                if missing_features:
                    st.error(f"Your CSV is missing {len(missing_features)} required feature(s).")
                    st.write("Missing columns:", missing_features)
                else:
                    X = data.loc[:, features].copy()
                    for col in features:
                        X[col] = pd.to_numeric(X[col], errors="coerce")
                    X = X.replace([np.inf, -np.inf], np.nan)
                    missing_cells = int(X.isna().sum().sum())
                    if missing_cells:
                        st.warning(f"{missing_cells:,} missing or non-numeric feature values found. They will be filled using the median of each column in this uploaded file.")
                        X = X.fillna(X.median(numeric_only=True)).fillna(0)
                    if st.button("Run intrusion detection", type="primary"):
                        with st.spinner("Analyzing network flows..."):
                            predictions = model.predict(X)
                            labels = encoder.inverse_transform(np.asarray(predictions, dtype=int))
                            result = data.copy()
                            result["Predicted_Label"] = labels
                            result["Traffic_Status"] = np.where(
                                pd.Series(labels).astype(str).str.upper().eq("BENIGN"),
                                "Benign", "Malicious"
                            )
                            counts = pd.Series(labels).value_counts()
                            m1, m2, m3 = st.columns(3)
                            m1.metric("Flows analyzed", f"{len(result):,}")
                            m2.metric("Benign flows", f"{(result['Traffic_Status'] == 'Benign').sum():,}")
                            m3.metric("Malicious flows", f"{(result['Traffic_Status'] == 'Malicious').sum():,}")
                            st.subheader("Predicted class distribution")
                            chart_df = counts.rename_axis("Predicted class").reset_index(name="Flows")
                            fig = px.bar(chart_df, x="Predicted class", y="Flows", color="Predicted class")
                            fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                                              plot_bgcolor="rgba(0,0,0,0)", showlegend=False,
                                              xaxis_tickangle=-25)
                            st.plotly_chart(fig, use_container_width=True)
                            st.subheader("Prediction results")
                            st.dataframe(result.head(100), use_container_width=True)
                            csv = result.to_csv(index=False).encode("utf-8")
                            st.download_button("Download prediction results", csv,
                                               file_name="NetSpective_Predictions.csv",
                                               mime="text/csv")
                            if extra_features:
                                st.caption(f"Ignored {len(extra_features)} extra column(s): {extra_features}")
            except Exception as exc:
                st.error(f"Could not process this CSV: {exc}")
        st.warning("Important: this dashboard applies median imputation to missing values in the uploaded file. For the most reliable predictions, upload data prepared using the same preprocessing steps as the model's training data.")

elif page == "About":
    show_hero()
    heading("About the project")
    st.write("""
    **NetSpective** is an AIML Sprint 2 project focused on intelligent network behavior analysis
    and intrusion detection using the CIC-IDS2017 dataset.

    The workflow includes data cleaning, exploratory data analysis, model comparison,
    optimized XGBoost classification, and a prediction interface for new network-flow records.
    """)
    st.subheader("Project snapshot")
    details = pd.DataFrame({
        "Item": ["Dataset", "Original size", "Cleaned size", "Input features", "Traffic classes",
                 "Selected model", "Accuracy", "Macro F1-score"],
        "Project detail": ["CIC-IDS2017", "Approximately 2.83 million rows", "Approximately 2.58 million rows",
                           "78", "15", "Optimized XGBoost", "99.34%", "93.57%"]
    })
    st.dataframe(details, use_container_width=True, hide_index=True)
    st.caption("Project evaluation figures are based on the results shared during development.")
