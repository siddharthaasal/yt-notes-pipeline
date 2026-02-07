import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def save_notes(video_id: str, content: str) -> str:
    """
    Saves the content to an MDX file in the data directory.
    Returns the absolute path of the saved file.
    """
    print(f"DEBUG: Saving notes for video {video_id}...")
    os.makedirs(DATA_DIR, exist_ok=True)
    filename = f"{video_id}.mdx"
    filepath = os.path.join(DATA_DIR, filename)
    print(f"DEBUG: Target filepath: {filepath}")

    with open(filepath, "w") as f:
        f.write(content)

    print("DEBUG: File saved successfully.")
    return filepath
