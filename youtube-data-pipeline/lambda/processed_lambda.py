import json
import boto3
from datetime import datetime

s3 = boto3.client("s3")

def lambda_handler(event, context):
    bucket = event["Records"][0]["s3"]["bucket"]["name"]
    key = event["Records"][0]["s3"]["object"]["key"]

    raw = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode("utf-8")
    data = json.loads(raw)

    clean_list = []
    for item in data.get("items", []):
        clean_list.append({
            "videoId": item["id"].get("videoId"),
            "title": item["snippet"]["title"],
            "publishedAt": item["snippet"]["publishedAt"]
        })

    out_name = key.replace(".json", ".jsonl")
    out_key = f"processed/{out_name}"

    s3.put_object(
        Bucket="youtube-processed-zone-bucket",
        Key=out_key,
        Body="\n".join([json.dumps(x) for x in clean_list])
    )

    return {"status": "success", "output": out_key}
