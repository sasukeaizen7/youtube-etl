import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")

# url = f"https://youtube.googleapis.com/youtube/v3/channels?part=ContentDetails&forHandle={channel_handle}&key={API_KEY}"

# response = requests.get(url)
# if response.status_code == 200:
#     data = response.json()
#     if "items" in data and len(data["items"]) > 0:
#         channel_id = data["items"][0]["id"]
#         print(f"Channel ID for {channel_handle}: {channel_id}")
#     else:
#         print(f"No channel found for handle: {channel_handle}")

# print(json.dumps(data, indent=4))
# json.dump(data, open("video_stats.json", "w"), indent=4)
# channel_playlist_id = data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
# print(f"Channel playlist ID for {channel_handle}: {channel_playlist_id}")
def get_playlist_id ():
    channel_handle = "TheElevateHouse"
    try:
            url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={channel_handle}&key={API_KEY}"
            response = requests.get(url)
            response.raise_for_status()  # Raise an exception for HTTP errors
            if response.status_code == 200:
                data = response.json()
                if "items" in data and len(data["items"]) > 0:
                    channel_id = data["items"][0]["id"]
                    print(f"Channel ID for {channel_handle}: {channel_id}")
                else:
                    print(f"No channel found for handle: {channel_handle}")

            channel_playlist_id = data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
            return channel_playlist_id
    except requests.exceptions.RequestException as e:
        raise e

if __name__ == "__main__":
    

    playlist_id = get_playlist_id()
    print(f"Channel playlist ID: {playlist_id}")
