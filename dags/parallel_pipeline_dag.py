from datetime import datetime
import time

from airflow.decorators import dag, task


@dag(
    dag_id="parallel_pipeline_demo",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["monitoring", "parallel"],
)
def parallel_pipeline_demo():

    @task
    def start_pipeline():
        print("Starting parallel pipeline...")
        return "start"

    @task
    def process_sales_data(_):
        print("Processing sales data...")
        time.sleep(8)
        return {"sales_rows": 500}

    @task
    def process_customer_data(_):
        print("Processing customer data...")
        time.sleep(8)
        return {"customer_rows": 300}

    @task
    def process_product_data(_):
        print("Processing product data...")
        time.sleep(8)
        return {"product_rows": 100}

    @task
    def merge_results(sales, customers, products):
        print("Merging results...")
        print(f"Sales: {sales}")
        print(f"Customers: {customers}")
        print(f"Products: {products}")
        time.sleep(3)
        print("Merge completed.")

    start = start_pipeline()

    sales = process_sales_data(start)
    customers = process_customer_data(start)
    products = process_product_data(start)

    merge_results(sales, customers, products)


parallel_pipeline_demo()
