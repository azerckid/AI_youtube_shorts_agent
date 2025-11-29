from openai import OpenAI
from google.adk.tools.tool_context import ToolContext
from google.genai import types

client = OpenAI()


async def generate_narrations(tool_context: ToolContext):
    content_plan_output = tool_context.state.get("content_plan_output")
    scenes = content_plan_output.get("scenes")

    existing_artifacts = await tool_context.list_artifacts()

    generated_audio = []

    for scene in scenes:
        scene_id = scene.get("scene_id")
        script = scene.get("script")
        filename = f"scene_{scene_id}_narration.mp3"

        if filename in existing_artifacts:
            generated_audio.append(
                {
                    "scene_id": scene_id,
                    "filename": filename,
                    "script": script[:50] + "...",
                }
            )
            continue

        response = client.audio.speech.create(
            model="tts-1", voice="alloy", input=script
        )

        artifact = types.Part(
            inline_data=types.Blob(mime_type="audio/mpeg", data=response.content)
        )

        await tool_context.save_artifact(
            filename=filename,
            artifact=artifact,
        )

        generated_audio.append(
            {
                "scene_id": scene_id,
                "filename": filename,
                "script": script[:50] + "...",
            }
        )

    return {
        "total_audio_files": len(generated_audio),
        "generated_audio": generated_audio,
        "status": "complete",
    }
