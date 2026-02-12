import os
import json
import requests

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/drive"]


def get_drive_service():
    creds = Credentials(
        token=None,
        refresh_token=os.environ["GOOGLE_OAUTH_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["GOOGLE_OAUTH_CLIENT_ID"],
        client_secret=os.environ["GOOGLE_OAUTH_CLIENT_SECRET"],
        scopes=SCOPES,
    )
    return build("drive", "v3", credentials=creds)


def main():

    drive = get_drive_service()
    about = drive.about().get(fields="user").execute()
    print("✅ Google Drive auth OK:", about)

    file_id = os.environ["USERS_CSV_DRIVE_FILE_ID"]
    meta = drive.files().get(fileId=file_id, fields="id,name,mimeType").execute()
    print("✅ users.csv доступен:", meta)

    root_id = os.environ["DRIVE_ROOT_FOLDER_ID"]
    root_meta = drive.files().get(fileId=root_id, fields="id,name").execute()
    print("✅ DRIVE_ROOT_FOLDER_ID доступен:", root_meta)

    key = os.environ["RAPIDAPI_KEY"]
    headers = {
        "x-rapidapi-key": key,
        "x-rapidapi-host": "tiktok-scraper7.p.rapidapi.com",
    }
  
    url = "https://tiktok-scraper7.p.rapidapi.com/"
    r = requests.get(url, headers=headers, timeout=20)
    print("RapidAPI status:", r.status_code)
    print("RapidAPI response (first 200 chars):", r.text[:200])


if __name__ == "__main__":
    main()

