# Loan Approval Predictor
An end-to-end Machine Learning web application that predicts whether a loan application will be approved or rejected based on applicant financial and personal details.
**[Try the Live App Here](https://loan-approval-predictor-archana.streamlit.app)**
---
## Overview
Financial institutions evaluate multiple factors before approving a loan. This project automates that decision-making process using a **Random Forest Classifier** trained on applicant data and deployed as an interactive web app with **Streamlit**.
## Tech Stack
* **Language:** Python
* **Machine Learning:** Scikit-Learn (Random Forest Classifier)
* **Data Processing:** Pandas, NumPy
* **Web  Framework & Deployment:** Streamlit, Streamlit Community Cloud
* **Version Control:** Git & GitHub
## Key Features
* **Real-Time Predictions:** Users enter applicant details (income, loan amount, credit history, employment status, etc.) and get an instant approval prediction.
* **High Modal Accuracy:** Trained and evaluated using Scikit-learn, achieving **99.50% accuracy** on test data.
* **Interactive UI:** Clean, user-friendly interface accessible directly from any browser.
## project Structure
```text
loan-approval-predictor/
  - app.py                # Streamlit web application
  - train.py              # Model training script
  - model.pkl             # Trained Random Forest model
  - requirements.txt      # Python dependencies
  - LICENSE               # MIT License
  - README.md             # Project documentation
```
## Run Locally
1. **Clone the repository:**
```bash
git clone https://github.com/archanareddy-245/loan-approval-predictor.git
cd loan-approval-predictor
```
2. **Install dependencies:**
```bash
pip install -r requirements.txt
```
3. **Run the Streamlit app:**
```bash
streamlit run app.py
```
---
*Built by [Archana Bandlapalli](https://github.com/archanareddy-245)*
