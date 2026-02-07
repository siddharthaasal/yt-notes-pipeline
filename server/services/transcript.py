from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs


def extract_video_id(url: str) -> str:
    """
    Extracts the video ID from a YouTube URL.
    Supports:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    """
    parsed = urlparse(url)
    if parsed.hostname == "youtu.be":
        return parsed.path[1:]
    if parsed.hostname in ("www.youtube.com", "youtube.com"):
        if parsed.path == "/watch":
            p = parse_qs(parsed.query)
            if "v" in p:
                return p["v"][0]

    # Fallback or error
    raise ValueError("Could not extract video ID from URL")


def get_transcript(video_id: str) -> str:
    """
    Fetches the transcript for a given video ID and returns it as a single string.
    """
    try:
        api = YouTubeTranscriptApi()
        transcript_list = api.fetch(video_id)
        # Join all text parts
        full_text = " ".join([entry.text for entry in transcript_list])
        return full_text
    except Exception as e:
        raise Exception(f"Failed to fetch transcript: {str(e)}")
