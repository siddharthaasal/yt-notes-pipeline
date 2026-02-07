from services.transcript import get_transcript, extract_video_id
from services.llm import generate_notes
from services.storage import save_notes
from rich.console import Console
import json
import asyncio

console = Console()


class NotesWorkflow:
    def __init__(self, url: str):
        self.url = url

    async def run(self):
        """
        Runs the workflow and yields progress JSON strings.
        """
        try:
            # Step 1: Initialize
            console.log(f"[bold cyan]Starting workflow for URL:[/bold cyan] {self.url}")
            yield (
                json.dumps(
                    {
                        "step": "init",
                        "message": "Initializing workflow...",
                        "status": "running",
                    }
                )
                + "\n"
            )
            await asyncio.sleep(0.5)  # Simulate slight delay for UX

            # Step 2: Extract ID
            console.log("[yellow]Step 1: Extracting Video ID...[/yellow]")
            yield (
                json.dumps(
                    {
                        "step": "extract_id",
                        "message": "Extracting Video ID...",
                        "status": "running",
                    }
                )
                + "\n"
            )
            video_id = extract_video_id(self.url)
            console.log(f"[green]Video ID extracted:[/green] {video_id}")
            yield (
                json.dumps(
                    {
                        "step": "extract_id",
                        "message": f"Extracted ID: {video_id}",
                        "status": "completed",
                    }
                )
                + "\n"
            )

            # Step 3: Fetch Transcript
            console.log("[yellow]Step 2: Fetching Transcript...[/yellow]")
            yield (
                json.dumps(
                    {
                        "step": "transcript",
                        "message": "Fetching transcript from YouTube...",
                        "status": "running",
                    }
                )
                + "\n"
            )
            transcript = get_transcript(video_id)
            transcript_preview = (
                transcript[:50] + "..." if len(transcript) > 50 else transcript
            )
            console.log(f"[green]Transcript fetched:[/green] {len(transcript)} chars")
            yield (
                json.dumps(
                    {
                        "step": "transcript",
                        "message": "Transcript fetched successfully",
                        "status": "completed",
                    }
                )
                + "\n"
            )

            # Step 4: Generate Notes
            console.log("[yellow]Step 3: Generating Notes with Gemini...[/yellow]")
            yield (
                json.dumps(
                    {
                        "step": "generate_notes",
                        "message": "Generating notes with Gemini...",
                        "status": "running",
                    }
                )
                + "\n"
            )
            notes = generate_notes(transcript)
            console.log("[green]Notes generated successfully[/green]")
            yield (
                json.dumps(
                    {
                        "step": "generate_notes",
                        "message": "Notes generated successfully",
                        "status": "completed",
                    }
                )
                + "\n"
            )

            # Step 5: Save Notes
            console.log("[yellow]Step 4: Saving Notes...[/yellow]")
            yield (
                json.dumps(
                    {
                        "step": "save_notes",
                        "message": "Saving notes to file...",
                        "status": "running",
                    }
                )
                + "\n"
            )
            filepath = save_notes(video_id, notes)
            console.log(f"[bold green]Notes saved to:[/bold green] {filepath}")
            yield (
                json.dumps(
                    {
                        "step": "save_notes",
                        "message": f"Notes saved to {filepath}",
                        "status": "completed",
                        "filepath": filepath,
                    }
                )
                + "\n"
            )

            # Step 6: Finish
            console.log("[bold green]Workflow Completed Successfully![/bold green]")
            yield (
                json.dumps(
                    {
                        "step": "workflow",
                        "message": "Workflow completed",
                        "status": "finished",
                        "data": {"filepath": filepath},
                    }
                )
                + "\n"
            )

        except Exception as e:
            console.log(f"[bold red]Workflow Error:[/bold red] {str(e)}")
            yield (
                json.dumps({"step": "error", "message": str(e), "status": "failed"})
                + "\n"
            )
            # We don't raise here to allow the error message to stream to the client
