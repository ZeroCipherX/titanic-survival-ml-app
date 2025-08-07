# Titanic Survival Predictor 🚢

This app predicts whether someone with your characteristics would have survived the Titanic disaster, using a real machine learning model trained on historical data.

## Features
- Easy-to-use web interface 
- Enter your details using dropdowns and sliders
- Get an instant prediction with a friendly explanation
- Learn about the Titanic dataset and how the model works

## How to Run the App

### 1. Requirements
- Python 3.8+
- [pip](https://pip.pypa.io/en/stable/)

### 2. Setup (First Time Only)
Open a terminal in this project folder and run:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

If you don't have a `requirements.txt`, install dependencies manually:
```bash
pip install streamlit pandas scikit-learn==1.6.1
```

### 3. Start the App
```bash
venv/bin/streamlit run app.py
```

- The terminal will show a local URL (e.g., http://localhost:8501). Open it in your web browser.

## How to Use
1. **Fill out your details** in the sidebar (left side):
    - Ticket class (First, Second, Third)
    - Age
    - Number of siblings/spouses and parents/children with you
    - Ticket fare
    - Gender
    - Port where you boarded the Titanic
2. **Click "Predict Survival"**
3. See your prediction and a friendly explanation!

## About the Model
- The model is a Logistic Regression trained on the real Titanic passenger data.
- It looks at factors like age, ticket class, fare, gender, and more to make its prediction.
- This is for educational and demonstration purposes only.

## Troubleshooting
- If you see a warning about scikit-learn versions, make sure you have version 1.6.1 installed:
  ```bash
  pip install scikit-learn==1.6.1
  ```
- If you have issues with missing packages, install them as shown above.

## Credits
- Titanic dataset: [Kaggle Titanic: Machine Learning from Disaster](https://www.kaggle.com/c/titanic)
- App by ZeroCipherX

---
Enjoy exploring what might have happened to you on the Titanic! 🛳️ 