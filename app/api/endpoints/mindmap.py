from fastapi import APIRouter
from fastapi.responses import FileResponse
from crewai import Agent, Task, Crew
from app.api.models.notes import Notes
import xmind
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

@router.post("/mindmap/", response_class=FileResponse)
async def generate_mindmap(notes: Notes):
    mindmap_generator = Agent(
        role='Expert Mindmap Creator',
        goal='Create a mindmap from the given notes.',
        backstory='An expert in creating mindmaps from text content.',
        verbose=True,
        allow_delegation=False,
    )

    mindmap_task = Task(
        description=f'Create a mindmap from the following notes: {notes.notes}. The output should be a hierarchical structure with a central topic and sub-topics.',
        agent=mindmap_generator,
        expected_output="A hierarchical structure of the notes, with a central topic and sub-topics."
    )

    crew = Crew(
        agents=[mindmap_generator],
        tasks=[mindmap_task],
        verbose=2
    )

    mindmap_structure = crew.kickoff()

    workbook = xmind.load("template.xmind")
    sheet = workbook.getPrimarySheet()
    root_topic = sheet.getRootTopic()
    root_topic.setTitle("Mind Map")
    
    # This is a simplified example. A more robust solution would parse the mindmap_structure 
    # and create the topics and sub-topics recursively.
    for note in notes.notes:
        topic = root_topic.addSubTopic()
        topic.setTitle(note.section)
        sub_topic = topic.addSubTopic()
        sub_topic.setTitle(note.content)

    xmind.save(workbook, "mindmap.xmind")
    
    return FileResponse("mindmap.xmind", media_type='application/vnd.xmind.workbook', filename="mindmap.xmind")
