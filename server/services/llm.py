import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.environ["GEMINI_API_KEY"])

PROMPT_TEMPLATE = """
You are an expert note-taker. Your task is to provide detailed, structured notes from the following YouTube video transcript.

Transcript:
{transcript}

Please format your response as an MDX file with the following structure:
---
title: "Video Title (Infer from context or use generic)"
date: "YYYY-MM-DD"
tags: ["YouTube", "Notes"]
---

# Summary
A concise summary of the video content.

# Key Takeaways
- Bullet points of the main ideas.

# Detailed Notes
Structure the notes with clear headings and subheadings. Use code blocks where appropriate.
"""


def generate_notes(transcript: str) -> str:
    """
    Generates detailed notes from the transcript using Gemini.
    """
    print("DEBUG: Initializing Gemini model...")
    model = genai.GenerativeModel("gemini-2.5-flash")
    print(f"DEBUG: Sending transcript to Gemini (length: {len(transcript)})...")
    try:
        response = model.generate_content(PROMPT_TEMPLATE.format(transcript=transcript))
        print(f"DEBUG: Gemini response received. Candidates: {response.candidates}")
        return response.text
    except Exception as e:
        print(f"DEBUG: Error generating notes: {e}")
        raise e
