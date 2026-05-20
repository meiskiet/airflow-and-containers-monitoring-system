from datetime import datetime
import time

from airflow.decorators import dag, task


@dag(
    dag_id="success_pipeline_demo",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["monitoring", "success"],
)
def success_pipeline_demo():

    @task
    def extract_orders():
        print("Extracting orders from source system...")
        time.sleep(2)
        return [
            {"order_id": 1, "amount": 100},
            {"order_id": 2, "amount": 250},
            {"order_id": 3, "amount": 400},
        ]

    @task
    def transform_orders(orders):
        print("Transforming orders...")
        time.sleep(2)
        total_revenue = sum(order["amount"] for order in orders)
        return {
            "order_count": len(orders),
            "total_revenue": total_revenue,
            "avg_order_value": total_revenue / len(orders),
        }

    @task
    def load_summary(summary):
        print(f"Loading summary to warehouse: {summary}")
        time.sleep(2)
        print("Load completed.")

    orders = extract_orders()
    summary = transform_orders(orders)
    load_summary(summary)


success_pipeline_demo()
