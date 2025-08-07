import streamlit as st
import pandas as pd
import pickle

# --- Set sidebar width using custom CSS ---
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        min-width: 400px;
        max-width: 500px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- App Title and Description ---
st.title('Will You Survive the Titanic?')
st.markdown('''
Welcome to the Titanic Survival Predictor! 🚢

This simple app uses a real machine learning model trained on data from the Titanic disaster to predict whether someone with your characteristics would have survived. Just fill out the information in the sidebar and click the button below to see your result.
''')

# --- Background Information ---
st.markdown('''
### About This App
The Titanic was a famous ship that tragically sank in 1912. Many people did not survive, but some did. Researchers have studied the data from the passengers to understand what factors made survival more likely. This app uses that data to make a prediction for you!

**How to use this app:**
- Use the sidebar on the left to enter your details.
- Each field has a short explanation to help you.
- When you are ready, click the "Predict Survival" button.
''')

# Load the trained model
with open('logistic_regression_model.pkl', 'rb') as f:
    logmodel = pickle.load(f)

# --- User Input Function with Explanations ---
def get_user_input():
    st.sidebar.header('Enter Your Details')
    st.sidebar.markdown('Please fill out the following information about yourself:')

    pclass = st.sidebar.selectbox(
        'Ticket Class',
        options=[1, 2, 3],
        format_func=lambda x: f"{x} - {'First' if x==1 else 'Second' if x==2 else 'Third'} Class",
        help='1 = First Class (most expensive), 2 = Second Class, 3 = Third Class (least expensive)'
    )
    st.sidebar.caption('Select your ticket class. First Class is the most expensive, Third Class is the least.')

    age = st.sidebar.slider(
        'Age', 0.0, 80.0, 30.0,
        help='Your age in years.'
    )
    st.sidebar.caption('Choose your age.')

    sibsp = st.sidebar.slider(
        'Number of Siblings/Spouses Aboard', 0, 8, 0,
        help='How many brothers, sisters, or spouses you are traveling with.'
    )
    st.sidebar.caption('How many siblings or spouses are with you?')

    parch = st.sidebar.slider(
        'Number of Parents/Children Aboard', 0, 6, 0,
        help='How many parents or children you are traveling with.'
    )
    st.sidebar.caption('How many parents or children are with you?')

    fare = st.sidebar.slider(
        'Ticket Fare (£)', 0.0, 500.0, 0.0,
        help='How much you paid for your ticket (in British Pounds).'
    )
    st.sidebar.caption('How much did you pay for your ticket?')

    sex = st.sidebar.selectbox(
        'Sex',
        options=['male', 'female'],
        help='Your gender as listed on the ticket.'
    )
    st.sidebar.caption('Select your gender.')

    embarked = st.sidebar.selectbox(
        'Port of Embarkation',
        options=['C', 'Q', 'S'],
        format_func=lambda x: f"{x} - {'Cherbourg' if x=='C' else 'Queenstown' if x=='Q' else 'Southampton'}",
        help='Where you boarded the Titanic: C = Cherbourg, Q = Queenstown, S = Southampton.'
    )
    st.sidebar.caption('Where did you board the Titanic?')

    # Convert categorical features to numerical
    sex_male = 1 if sex == 'male' else 0
    embarked_q = 1 if embarked == 'Q' else 0
    embarked_s = 1 if embarked == 'S' else 0

    user_data = {
        'PassengerId': 0, # Not used for prediction
        'Pclass': pclass,
        'Age': age,
        'SibSp': sibsp,
        'Parch': parch,
        'Fare': fare,
        'male': sex_male,
        'Q': embarked_q,
        'S': embarked_s
    }

    features = pd.DataFrame(user_data, index=[0])
    return features

# --- Get user input ---
user_input_df = get_user_input()

# --- Prediction Button ---
if st.sidebar.button('Predict Survival'):
    prediction = logmodel.predict(user_input_df)
    st.subheader('Prediction Result')
    if prediction[0] == 0:
        st.error('Unfortunately, based on the information provided, the model predicts you **would NOT have survived** the Titanic disaster.')
        st.markdown('''
        **What does this mean?**
        
        This is just a prediction based on historical data. Many factors affected survival, and this model is not perfect. Please do not take this result personally!
        ''')
    else:
        st.success('Congratulations! Based on the information provided, the model predicts you **would have SURVIVED** the Titanic disaster!')
        st.markdown('''
        **What does this mean?**
        
        This is just a prediction based on historical data. Many factors affected survival, and this model is not perfect. Please do not take this result personally!
        ''')
else:
    st.info('Fill out your details in the sidebar and click "Predict Survival" to see your result.')
