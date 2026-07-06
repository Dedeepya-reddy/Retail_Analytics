
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def load_data():
    print("Loading cleaned retail dataset...")

def clean_data():
    print("Cleaning dataset...")

def feature_engineering():
    print("Creating RFM features...")

def train_prophet():
    print("Training Prophet model...")

def train_lstm():
    print("Training LSTM model...")

def train_xgboost():
    print("Training XGBoost model...")

def evaluate_models():
    print("Evaluating models...")

def log_mlflow():
    print("Logging results to MLflow...")

default_args = {
    "owner": "student",
    "start_date": datetime(2025, 1, 1),
}

with DAG(
    dag_id="Retail_ML_Pipeline",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
) as dag:

    task1 = PythonOperator(task_id="load_data", python_callable=load_data)
    task2 = PythonOperator(task_id="clean_data", python_callable=clean_data)
    task3 = PythonOperator(task_id="feature_engineering", python_callable=feature_engineering)
    task4 = PythonOperator(task_id="train_prophet", python_callable=train_prophet)
    task5 = PythonOperator(task_id="train_lstm", python_callable=train_lstm)
    task6 = PythonOperator(task_id="train_xgboost", python_callable=train_xgboost)
    task7 = PythonOperator(task_id="evaluate_models", python_callable=evaluate_models)
    task8 = PythonOperator(task_id="log_mlflow", python_callable=log_mlflow)

    task1 >> task2 >> task3 >> task4 >> task5 >> task6 >> task7 >> task8
