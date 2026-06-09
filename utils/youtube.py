from googleapiclient.discovery import build
import re
from youtube_transcript_api import YouTubeTranscriptApi

API_KEY = "AIzaSyA7OFy2ci1B2G_sRIM1oq0EGhIjg81ZwaQ"


def extract_video_id(url):
    pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(pattern, url)
    if match:
        return match.group(1)
    return None


def get_comments(video_url, max_results=20):
    video_id = extract_video_id(video_url)

    if not video_id:
        return [], None

    youtube = build("youtube", "v3", developerKey=API_KEY)

    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=max_results,
        textFormat="plainText"
    )

    response = request.execute()

    comments = []
    for item in response.get("items", []):
        comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
        comments.append(comment)

    return comments, video_id


def get_video_captions(video_id):
    transcript = YouTubeTranscriptApi.get_transcript(video_id)
    full_text = " ".join([t["text"] for t in transcript])
    return full_text
