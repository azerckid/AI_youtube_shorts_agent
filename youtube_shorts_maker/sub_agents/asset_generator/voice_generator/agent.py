from google.adk.agents import Agent
from google.adk.models import Gemini
from .prompt import VOICE_GENERATOR_DESCRIPTION, VOICE_GENERATOR_PROMPT
from .tools import generate_narrations

MODEL = Gemini(model="gemini-2.5-flash")

voice_generator_agent = Agent(
    name="VoiceGeneratorAgent",
    description=VOICE_GENERATOR_DESCRIPTION,
    instruction=VOICE_GENERATOR_PROMPT,
    model=MODEL,
    output_key="voice_generator_output",
    tools=[
        generate_narrations,
    ],
)
