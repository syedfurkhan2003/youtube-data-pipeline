-- Create Glue catalog DB
CREATE EXTERNAL DATABASE IF NOT EXISTS youtube_catalog;

-- Create external schema
CREATE EXTERNAL SCHEMA youtube_external
FROM DATA CATALOG
DATABASE 'youtube_catalog'
IAM_ROLE 'arn:aws:iam::<ACCOUNT_ID>:role/myRedshiftS3Role'
CREATE EXTERNAL DATABASE IF NOT EXISTS;

-- External table
CREATE EXTERNAL TABLE youtube_external.videos (
    videoId varchar,
    title varchar,
    publishedAt timestamp,
    load_date date
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
LOCATION 's3://youtube-curated-zone-bucket/curated/';
