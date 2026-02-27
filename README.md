# **Distributed Log & Event Streaming Pipeline**

---

## **Authors**

#### **<u>Jack Piatt</u>**

B.S. Computer Science<br/>
Distributed Systems & Scalable Data Pipelines

LinkedIn ➔ https://www.linkedin.com/in/jackpiatt<br/>
Email ➔ jackbpiatt@gmail.com

#### **<u>Nathan Ince</u>**

B.S. Computer Science<br/>
Distributed Systems & Scalable Data Pipelines

LinkedIn ➔ https://www.linkedin.com/in/nathanael-ince<br/>
Email ➔ dmince03@gmail.com

---

## **Overview**

This project builds an end-to-end event-driven engineering pipeline that ingests real-time logging events via Kafka, procesess them with PySpark, and orchestrates the entire workflow using Apache Airflow. 

The system combines:
- Real-time event ingestion
- Distributed stream processing
- Batch ETL
- SQL-based aggregations
- Workflow orchestration

---

## **Business Scenario**

A software company wants to:
- stream/output log data in real time
- detect suspicious activity as soon as possible
- persist raw logs to storage
- persist relevant log views to storage

---

## **Project Goals**

- Simulate 500+ real-time logging events
- Implement structured streaming ingestion
- Perform RDD-based batch processing
- Perform DataFrame / Spark SQL aggregations
- Orchestrate pipeline with Airflow

---

## **Tech Stack**

| Technology | Purpose |
| - | - |
| PySpark (RDDs) | Low-level data processing & custom transforms |
| PySpark (SQL) | DataFrame operations, aggregations, joins |
| Apache Kafka | Real-time event ingestion (producer/consumer) |
| Spark Streaming | Consuming Kafka topics in near real-time |
| Apache Airflow | DAG-based job orchestration & scheduling |

---

## **Architecture**

```
┌──────────────┐       ┌─────────────┐       ┌─────────────────────┐
│  Log Event   │       │             │       │  PySpark Streaming  │
│  Simulator   │─────▶│  Kafka      │──────▶│  Consumer / ETL     │
│  (Producer)  │       │  (Topic:    │       │  (Spark Structured  │
│              │       │  logs)      │       │   Streaming)        │
└──────────────┘       └─────────────┘       └──────────┬──────────┘
                                                        │
                                                        ▼
                                              ┌─────────────────────┐
                                              │  Raw Data Layer     │
                                              │  (Parquet / JSON)   │
                                              └──────────┬──────────┘
                                                         │
                                                         ▼
                                              ┌─────────────────────┐
                                              │  PySpark Batch ETL  │
                                              │  (Aggregations,     │
                                              │   Joins, Filters)   │
                                              └──────────┬──────────┘
                                                         │
                                                         ▼
                                              ┌─────────────────────┐
                                              │  Transformed Data   │
                                              │  (Parquet / CSV)    │
                                              └──────────┬──────────┘
                                                         │
                                                         ▼
                                              ┌─────────────────────┐
                                              │  Airflow DAG        │
                                              │  (Orchestration)    │
                                              └─────────────────────┘
```

---

## **Folder Structure**

```
project1/
├── README.md
├── data/
│   ├── logs.csv
│   ├── raw/                  # Raw Parquet output from streaming
│   └── transformed/          # Aggregated Parquet output from batch ETL
├── kafka/
│   └── producer.py
├── spark/
│   ├── stream_consumer.py
│   ├── batch_rdd_etl.py
│   └── batch_df_etl.py
├── airflow/
│   └── dags/
│       └── logs_dag.py
└── config/
    └── spark-defaults.conf
```

---

## **Contact Information**

**Nathan Ince**

- LinkedIn: https://www.linkedin.com/in/nathanael-ince
- Email: dmince03@gmail.com
- Phone: 910-286-7309

**Jack Piatt**
LinkedIn ➔ (https://www.linkedin.com/in/jackpiatt)
Email ➔ jackbpiatt@gmail.com
