from fastapi import APIRouter
from crewai import Agent, Task, Crew
from app.api.models.notes import Notes
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

@router.post("/summary/", response_model=Notes)
async def generate_summary(notes: Notes):
    
    summarizer = Agent(
        role='Expert Summarizer',
        goal='Summarize the given notes effectively.',
        backstory='An expert in summarizing text content.',
        verbose=True,
        allow_delegation=False,
    )

    summarize_task = Task(
        description=f'Summarize the following notes: {notes.notes}',
        agent=summarizer,
        expected_output="A concise summary of the notes."
    )

    crew = Crew(
        agents=[summarizer],
        tasks=[summarize_task],
        verbose=2
    )

    summary = crew.kickoff()
    notes.summary = summary
    return notes
