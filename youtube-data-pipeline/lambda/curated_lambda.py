import json
import boto3
from datetime import datetime

s3 = boto3.client("s3")

def lambda_handler(event, context):
    bucket = event["Records"][0]["s3"]["bucket"]["name"]
    key = event["Records"][0]["s3"]["object"]["key"]

    raw_lines = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode("utf-8").split("\n")

    enriched = []
    for line in raw_lines:
        if line.strip():
            obj = json.loads(line)
            obj["load_date"] = datetime.utcnow().strftime("%Y-%m-%d")
            enriched.append(obj)

    out_key = f"curated/{datetime.utcnow().strftime('%Y/%m/%d')}/data.jsonl"

    s3.put_object(
        Bucket="youtube-curated-zone-bucket",
        Key=out_key,
        Body="\n".join([json.dumps(x) for x in enriched])
    )

    return {"status": "success", "file": out_key}
