from datetime import datetime
import time

from airflow.decorators import dag, task


@dag(
    dag_id="slow_pipeline_demo",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["monitoring", "slow"],
)
def slow_pipeline_demo():

    @task
    def slow_extract():
        print("Starting slow extract...")
        time.sleep(15)
        print("Slow extract completed.")
        return {"rows": 1000}

    @task
    def slow_transform(data):
        print(f"Starting slow transform for {data['rows']} rows...")
        time.sleep(20)
        print("Slow transform completed.")
        return {"processed_rows": data["rows"]}

    @task
    def slow_load(data):
        print(f"Starting slow load: {data}")
        time.sleep(10)
        print("Slow load completed.")

    extracted = slow_extract()
    transformed = slow_transform(extracted)
    slow_load(transformed)


slow_pipeline_demo()
