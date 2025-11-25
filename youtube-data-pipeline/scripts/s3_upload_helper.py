import subprocess

BUCKET = "youtube-landing-zone-bucket"

def upload_to_s3(**kwargs):
    file_path, file_name = kwargs["ti"].xcom_pull("extract_youtube_api")

    command = f"aws s3 cp {file_path} s3://{BUCKET}/{file_name}"
    subprocess.run(command, shell=True, check=True)

    return True
