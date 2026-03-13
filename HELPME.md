# **Quick Start Guide**

Follow these steps to run the project.

---

## **Install Dependencies**

```
pip install -e ".[dev]"
```

```
pip install -r requirements.txt
```

---

## **Configure Local Environment**

Create `.env.local` at the root level of this project based on `.env.local.example`.

---

## **Starting/Stopping Docker Containers (Local Environment)**

1. Launch `Docker Desktop`

Run the following commands from the root folder of this project:

To Start Container:

``` powershell
docker compose -f ./docker-compose-local.yml --env-file ./.env.local up -d
```

To Stop Container:

``` powershell
docker compose -f .docker-compose-local.yml --env-file ./.env.local down
```

---

## **Streaming Thing**

```
spark-submit \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.1.1 \
  src/scripts/transformations.py

spark-submit \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.1.1 \
  src/scripts/stream_to_bronze.py



```