import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

email = os.getenv("CONFLUENCE_EMAIL")
token = os.getenv("CONFLUENCE_API_KEY")
base_url = os.getenv("CONFLUENCE_BASE_URL", "https://icm-jira.atlassian.net/wiki")
space_key = os.getenv("CONFLUENCE_SPACE_KEY", "PS")

url = f"{base_url}/rest/api/space/{space_key}"

response = requests.get(url, auth=HTTPBasicAuth(email, token))

print("Status Code:", response.status_code)
print("Response:")
print(response.text)
