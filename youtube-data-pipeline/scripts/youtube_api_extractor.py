import requests
import json
from datetime import datetime
import os

API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID = "UC_x5XG1OV2P6uZZ5FSM9Ttw"  # Google Developers channel

def extract_youtube_data():
    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "key": API_KEY,
        "channelId": CHANNEL_ID,
        "part": "snippet",
        "maxResults": 20,
        "order": "date"
    }

    r = requests.get(url, params=params)
    data = r.json()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"youtube_data_{timestamp}.json"
    file_path = f"/home/ubuntu/{file_name}"

    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

    return file_path, file_name
