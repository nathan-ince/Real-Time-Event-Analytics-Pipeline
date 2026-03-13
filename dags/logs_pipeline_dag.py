from datetime import datetime, timedelta
from pathlib import Path

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator
from airflow.sensors.filesystem import FileSensor
from src.scripts.stream_to_bronze import run_stream_to_bronze

from src.scripts.transformations import run_bronze_to_gold
from src.scripts.producer import main as run_producer

from kafka import KafkaConsumer
from pipeline.constants.kafka import KAFKA_LOGS_TOPIC_NAME, KAFKA_BOOTSTRAP_SERVERS


PROJECT_ROOT = "/opt/airflow/project"
BRONZE_PATH = f"{PROJECT_ROOT}/output/bronze/http"
GOLD_PATH = f"{PROJECT_ROOT}/output/gold"


def check_kafka_topic() -> None:
    consumer = KafkaConsumer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        consumer_timeout_ms=5000,
    )

    topics = consumer.topics()
    if KAFKA_LOGS_TOPIC_NAME not in topics:
        raise ValueError(f"Kafka topic not found: {KAFKA_LOGS_TOPIC_NAME}")

    print(f"Kafka topic exists: {KAFKA_LOGS_TOPIC_NAME}")
    consumer.close()


def validate_output() -> None:
    gold_path = Path(GOLD_PATH)

    if not gold_path.exists():
        raise FileNotFoundError(f"Gold path does not exist: {gold_path}")

    parquet_files = list(gold_path.rglob("*.parquet"))
    if not parquet_files:
        raise FileNotFoundError(f"No parquet files found under: {gold_path}")

    expected_dirs = [
        "request_count_per_route",
        "request_count_per_route_response_status_code",
        "request_count_per_country",
        "request_count_per_ip_address",
        "request_count_per_response_status_code_series",
        "products",
        "avg_latency_per_endpoint",
        "status_per_endpoint",
        "errors_per_endpoint",
        "request_count_per_endpoint",
    ]

    for d in expected_dirs:
        if not (gold_path / d).exists():
            print(f"ERROR: Missing expected gold output directory: {d}")
            raise FileNotFoundError(f"Missing expected gold output directory: {d}")

    print("Gold output validation passed.")
    print(f"Found {len(parquet_files)} parquet file(s) in gold output.")


default_args = {
    "owner": "Jack and Nathan",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
    "email_on_failure": True,
}

with DAG(
    dag_id="logs_pipeline",
    description="Kafka to bronze to gold log pipeline",
    start_date=datetime(2026, 3, 13),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    params={
        "date": "2026-03-13"
    },
    tags=["logs", "kafka", "spark", "airflow"],
) as dag:

    start = EmptyOperator(task_id="start")

    check_kafka_topic_task = PythonOperator(
        task_id="check_kafka_topic",
        python_callable=check_kafka_topic,
    )

    run_producer_task = PythonOperator(
    task_id="run_producer",
    python_callable=run_producer,
    op_kwargs={"run_seconds": 60},
)

    run_stream_to_bronze_task = PythonOperator(
        task_id="run_stream_to_bronze",
        python_callable=run_stream_to_bronze,
    )

    wait_for_bronze_data = FileSensor(
        task_id="wait_for_bronze_data",
        filepath="output/bronze/http",
        fs_conn_id="fs_default",
        poke_interval=15,
        timeout=300,
        mode="poke",
    )

    run_bronze_to_gold_task = PythonOperator(
        task_id="run_bronze_to_gold",
        python_callable=run_bronze_to_gold,
    )

    validate_output_task = PythonOperator(
        task_id="validate_output",
        python_callable=validate_output,
    )

    end = EmptyOperator(task_id="end")



start >> check_kafka_topic_task >> run_producer_task >> run_stream_to_bronze_task >> wait_for_bronze_data >> run_bronze_to_gold_task >> validate_output_task >> end