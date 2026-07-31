# COVID Digital Analytics Platform

This project was developed as part of my Data Engineering studies. The goal of the project is to collect, process, analyze, and visualize COVID-19 data using different data engineering tools.

The project includes an ETL pipeline, interactive dashboard, REST API, and MongoDB integration. Everything runs using Docker containers.

## Technologies used in this project are: 
```txt
•	Python
•	FastAPI
•	Dash & Plotly
•	PySpark
•	Snowflake
•	MongoDB
•	Docker
•	Docker Compose
•	Pandas

```
## Project Structure:
```text

covid-digital-analytics-platform
│
├── app/
│   ├── database/
│   ├── models/
│   ├── api.py
│   ├── main.py
│   └── services.py
│
├── dashboard/
│   ├── assets/
│   ├── charts/
│   ├── components/
│   ├── pages/
│   ├── utils/
│   ├── app.py
│   ├── callbacks.py
│   └── layout.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   ├── pipeline.py
│   ├── spark_session.py
│   └── main.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile.api
├── Dockerfile.dashboard
├── pyproject.toml
├── requirements.txt
└── README.md

```

## Main Features
```
•	Interactive dashboard
•	COVID-19 analytics
•	ETL pipeline using PySpark
•	REST API with FastAPI
•	MongoDB integration
•	Data visualization using Plotly
•	Docker support
```

## Requirements: 
Before running the project, install:
```txt
•	Docker Desktop
•	Git (optional)
```
## Run the Project
Clone the repository:
git clone https://github.com/abidjani/covid-digital-analytics-platform

## Go to the project folder:
cd covid-digital-analytics-platform

## to Start all services just type in your terminal:
docker compose up --build

The first build may take a few minutes.
________________________________________

## Open the Application
Dashboard
http://localhost:8050

## FastAPI Documentation
http://localhost:8000/docs

## Docker Containers:
The project uses three containers:
```txt
•	Dashboard
•	FastAPI
•	MongoDB
```
Docker Compose starts and connects all containers automatically.

## Author
Abid Ullah
Accenture Modern Data Engineer Bootcamp Student 
Riga, Latvia

## License
This project was created for educational purposes.




