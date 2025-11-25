🎬 YouTube Data Engineering Pipeline (Airflow + S3 + Lambda + Redshift)
🚀 End-to-End Serverless Real-Time Video Metadata Pipeline

This project is a fully-automated YouTube Data Engineering Pipeline built using:

Apache Airflow (EC2)

AWS S3 (Landing → Processed → Curated zones)

AWS Lambda (Data Transformation Layers)

Amazon Redshift Spectrum (External analytics layer)

YouTube Data API v3

Python

It demonstrates real-world cloud data engineering with automation, ETL, event-driven architecture, and data-lake design.

🏗 Architecture Overview
        YouTube Data API
                ↓
        Apache Airflow (EC2)
                ↓
        Landing S3 Bucket
                ↓ (Event Trigger)
         Lambda #1 (Processing)
                ↓
        Processed S3 Bucket
                ↓ (Event Trigger)
         Lambda #2 (Curating)
                ↓
        Curated S3 Bucket
                ↓
      Amazon Redshift Spectrum
                ↓
           Analytics / SQL

📂 Repository Structure
youtube-data-pipeline/
│
├── dags/
│   └── youtube_pipeline_dag.py
│
├── scripts/
│   ├── youtube_api_extractor.py
│   └── s3_upload_helper.py
│
├── lambda/
│   ├── processed_lambda.py
│   └── curated_lambda.py
│
├── architecture/
│   └── diagram.png
│
└── README.md

⚙️ Tech Stack
Layer	Tools
Orchestration	Apache Airflow (EC2)
Storage	Amazon S3
Compute	AWS Lambda
ETL	Python
Analytics	Amazon Redshift Spectrum
API Source	YouTube Data API v3
Security	IAM, CloudWatch
🚀 Pipeline Workflow
1️⃣ Airflow DAG (Extraction Layer)

Calls YouTube Data API daily

Saves raw JSON to EC2

Uploads to Landing S3 Zone

2️⃣ Lambda #1 — Processing Layer

Triggered when a new file lands.

Cleans & transforms raw JSON:

Extract video ID

Title

Published date

Adds processing timestamp

Outputs .jsonl file

Stored into:

s3://youtube-processed-zone-bucket/processed/

3️⃣ Lambda #2 — Curated Layer

Enriches and standardizes data:

Flattens JSON

Adds load date

Partitions by:
year/month/day/

Stored into:

s3://youtube-curated-zone-bucket/curated/2025/01/01/data.jsonl

4️⃣ Redshift Spectrum Layer

Reads curated .jsonl directly using external tables.

📜 Example Airflow DAG
with DAG(
    "youtube_data_pipeline",
    default_args={"owner": "airflow", "start_date": datetime(2025,1,1)},
    schedule_interval="@daily",
    catchup=False
) as dag:

🧩 Example Lambda Transformation
clean_list.append({
    "videoId": item["id"].get("videoId"),
    "title": item["snippet"]["title"],
    "publishedAt": item["snippet"]["publishedAt"]
})

🛢 Redshift External Table (Spectrum)
CREATE EXTERNAL TABLE youtube_external.videos (
    videoId varchar,
    title varchar,
    publishedAt timestamp,
    load_date date
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
LOCATION 's3://youtube-curated-zone-bucket/curated/';

📊 Analytical Queries
SELECT 
    DATE(publishedAt) AS date,
    COUNT(*) AS uploads
FROM youtube_external.videos
GROUP BY 1
ORDER BY 1 DESC;

🎯 Key Features

✔ Fully automated ETL pipeline
✔ Serverless data processing
✔ Data Lake design (Landing → Processed → Curated)
✔ Real-world workflows using Airflow
✔ Analytics-ready curated data in Redshift
✔ Production architecture with IAM security

🏁 Future Enhancements

Push curated data into Snowflake

Add Power BI dashboards

Implement CI/CD for Lambda

Add PySpark batch processing