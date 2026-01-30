import requests
from dotenv import load_dotenv
import os
load_dotenv()

API_KEY=os.getenv("API_KEY")
PAGESPEED_INSIGHTS_API_ENDPOINT="https://www.googleapis.com/pagespeedonline/v5/runPagespeed"

def get_json_report(url: str):
    response=requests.get(PAGESPEED_INSIGHTS_API_ENDPOINT, params={"url": url, "strategy": "desktop", "key": API_KEY})
    if response.status_code!=200:
        print("An error occured: ", response.status_code, response.text)
        return None
    data=response.json()
    return data