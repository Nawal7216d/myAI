#import requests

#api_key = "your_secret_api_key"

#headers = {
#   "Authorization": f"Bearer {api_key}"
#}

#response = requests.get(
#   "https://api.example.com/data",
#   headers=headers
#)
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("api_key")

print(api_key)