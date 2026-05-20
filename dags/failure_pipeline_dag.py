from datetime import datetime
import time

from airflow.decorators import dag, task


@dag(
    dag_id="failure_pipeline_demo",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["monitoring", "failure"],
)
def failure_pipeline_demo():

    @task
    def extract_data():
        print("Extracting data...")
        time.sleep(2)
        return {"records": 100}

    @task
    def validate_data(data):
        print(f"Validating data: {data}")
        time.sleep(2)

        # This is intentional for monitoring demo.
        raise ValueError("Data validation failed: missing required column 'customer_id'")

    @task
    def load_data():
        print("This task should not run because validation fails.")

    data = extract_data()
    validate_data(data) >> load_data()


failure_pipeline_demo()
