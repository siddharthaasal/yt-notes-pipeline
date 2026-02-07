from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from services.transcript import get_transcript, extract_video_id
from services.workflow import NotesWorkflow

app = FastAPI()


class VideoRequest(BaseModel):
    url: str


@app.get("/")
def read_root():
    return {"Hehe, I can scrape youtube videos content"}


@app.post("/transcript")
def fetch_transcript_endpoint(request: VideoRequest):
    try:
        video_id = extract_video_id(request.url)
        transcript = get_transcript(video_id)
        return {"transcript": transcript}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/generate-notes")
async def generate_notes_endpoint(request: VideoRequest):
    workflow = NotesWorkflow(request.url)
    return StreamingResponse(workflow.run(), media_type="application/x-ndjson")
