# yt-notes-pipeline

cd server
uv run uvicorn main:app --reload

curl -X POST http://127.0.0.1:8000/transcript \
 -H "Content-Type: application/json" \
 -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
