from datetime import datetime

from airflow.decorators import dag, task


@dag(
    dag_id="hello_airflow_monitoring",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["monitoring", "demo"],
)
def hello_airflow_monitoring():

    @task
    def extract():
        print("Extracting sample data...")
        return {"orders": 100, "revenue": 2500}

    @task
    def transform(data: dict):
        print(f"Transforming data: {data}")
        data["avg_order_value"] = data["revenue"] / data["orders"]
        return data

    @task
    def load(data: dict):
        print(f"Loading data: {data}")
        print("Pipeline completed successfully.")

    raw_data = extract()
    transformed_data = transform(raw_data)
    load(transformed_data)


hello_airflow_monitoring()
