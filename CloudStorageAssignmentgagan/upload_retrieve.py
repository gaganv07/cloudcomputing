import os
import requests
from dotenv import load_dotenv
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
BUCKET_NAME = "cricket-data"
FILE_NAME = "Gagan_24UG00203_match1.json"
if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("SUPABASE_URL or SUPABASE_KEY is missing in .env")
headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
}
print("Uploading file...")
with open(FILE_NAME, "rb") as file:
    response = requests.post(
        f"{SUPABASE_URL}/storage/v1/object/{BUCKET_NAME}/{FILE_NAME}",
        headers=headers,
        data=file
    )
print("\nRetrieving file...")

response = requests.get(
    f"{SUPABASE_URL}/storage/v1/object/{BUCKET_NAME}/{FILE_NAME}",
    headers=headers
)
print("Download status:", response.status_code)
if response.ok:
    print("\nRetrieved file content:")
    print(response.text)
else:
    print("Retrieval failed:")
    print(response.text)
print("\nRetrieving file...")
response = requests.get(
    f"{SUPABASE_URL}/storage/v1/object/{BUCKET_NAME}/{FILE_NAME}",
    headers=headers
)
