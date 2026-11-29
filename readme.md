# Smart Human Verification System

A Streamlit dashboard for classifying online accounts as Human or Bot.
This is the initial stage: predictions are simulated using fixed rules,
and charts use dummy data. No model is trained yet.

## Features
- Signup, login and logout
- Input validation
- SQLite database with hashed passwords
- Home, Charts and Verification pages

## Dataset (planned for EDA and training)
Users vs bots classification (Kaggle):
https://www.kaggle.com/datasets/juice0lover/users-vs-bots-classification

## Installation (Windows PowerShell)
```
python -m venv myenv
myenv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run
```
streamlit run app.py
```