from google.adk.agents import Agent
from google.adk.models import Gemini
from .prompt import VIDEO_ASSEMBLER_DESCRIPTION, VIDEO_ASSEMBLER_PROMPT
from .tools import assemble_video

MODEL = Gemini(model="gemini-2.5-flash")

video_assembler_agent = Agent(
    name="VideoAssemblerAgent",
    description=VIDEO_ASSEMBLER_DESCRIPTION,
    instruction=VIDEO_ASSEMBLER_PROMPT,
    model=MODEL,
    tools=[
        assemble_video,
    ],
)
