# NetSpective Dashboard

A multi-page Streamlit dashboard for the NetSpective CIC-IDS2017 intrusion-detection project.

## Included pages
- Overview
- Model Performance
- Attack Insights
- Prediction Centre
- About

## Folder setup
Keep these three trained model files in the same folder as `dashboard.py`:
- `optimized_xgboost_model.pkl`
- `label_encoder.pkl`
- `feature_names.pkl`

`model_performance.csv` may also be kept in the folder, although the dashboard currently displays the evaluation results recorded in the project notes.

## Run on Windows
1. Open this folder in VS Code.
2. Open Terminal > New Terminal.
3. Install dependencies:

   `python -m pip install -r requirements.txt`

4. Start the dashboard:

   `python -m streamlit run dashboard.py`

5. Open the local address printed in the terminal (normally http://localhost:8501).

## Prediction CSV requirements
The uploaded CSV must contain all 78 model feature columns used in training. An optional `Label` column is ignored. Columns are reordered to the saved `feature_names.pkl` order.

If values are missing or non-numeric, this app fills them with column medians calculated from the uploaded file. For best validity, use the same preprocessing as the training notebook. Predictions should be treated as model outputs, not as a substitute for security incident investigation.

## Important
Do not upload private or sensitive network traffic to a public hosting service unless you have permission and have reviewed the data-handling requirements.
