from datetime import datetime, timedelta
import os
import time

from airflow.decorators import dag, task


@dag(
    dag_id="retry_pipeline_demo",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["monitoring", "retry"],
    default_args={
        "retries": 2,
        "retry_delay": timedelta(seconds=20),
    },
)
def retry_pipeline_demo():

    @task
    def unstable_api_call():
        marker_file = "/tmp/airflow_retry_marker.txt"

        print("Calling unstable external API...")
        time.sleep(2)

        if not os.path.exists(marker_file):
            with open(marker_file, "w") as f:
                f.write("first_attempt_failed")

            raise ConnectionError("Temporary API failure. This should succeed on retry.")

        print("API call succeeded after retry.")
        return {"status": "success", "records": 50}

    @task
    def process_api_data(data):
        print(f"Processing API data: {data}")
        time.sleep(2)
        print("Processing completed.")

    data = unstable_api_call()
    process_api_data(data)


retry_pipeline_demo()
