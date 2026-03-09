# **Quick Start Guide**

Follow these steps to run the project.

---

## **Install Dependencies**

```
pip install -r requirements.txt
```

---

## **Configure Local Environment**

Create `.env.local` at the root level of this project based on `.env.local.example`.

---

## **Starting/Stopping Docker Containers (Local Environment)**

Launch `Docker Desktop`

Run the following commands from the root folder of this project:

To Start:

``` powershell
docker compose -f ./docker-compose-local.yml --env-file ./.env.local up -d
```

To Stop:

``` powershell
docker compose -f .docker-compose-local.yml --env-file ./.env.local down
```

---
