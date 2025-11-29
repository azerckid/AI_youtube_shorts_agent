import asyncio
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add project root to path
sys.path.append(os.getcwd())

from google.adk.tools.tool_context import ToolContext
from youtube_shorts_maker.sub_agents.asset_generator.voice_generator.tools import generate_narrations
from youtube_shorts_maker.sub_agents.asset_generator.image_generator.image_builder.tools import generate_images
from youtube_shorts_maker.sub_agents.video_assembler.tools import assemble_video
import google.genai.types as types

# Mock ToolContext to handle state and artifacts locally
class LocalToolContext(ToolContext):
    def __init__(self, state):
        self._state = state
        self.artifacts = {}

    @property
    def state(self):
        return self._state

    async def list_artifacts(self):
        return list(self.artifacts.keys())

    async def load_artifact(self, filename):
        return self.artifacts.get(filename)

    async def save_artifact(self, filename, artifact):
        print(f"💾 Saving artifact: {filename}")
        self.artifacts[filename] = artifact
        # Also save to disk for inspection
        if artifact.inline_data:
            with open(filename, "wb") as f:
                f.write(artifact.inline_data.data)
        return True

async def main():
    print("🚀 Starting Manual Video Generation for 'History of Coffee'...")

    # 1. Define Content Plan (Hardcoded for reliability)
    content_plan = {
        "scenes": [
            {
                "id": 1,
                "duration": 4,
                "narration": "Every perfect cup has a legend. Travel back to 9th-century Ethiopia and meet Kaldi, the unsuspecting goat herder.",
                "visual_description": "Misty Ethiopian mountainside. Kaldi watches his flock.",
                "embedded_text": "The Mythical Bean"
            },
            {
                "id": 2,
                "duration": 3,
                "narration": "He noticed his goats, after eating strange red berries, began to DANCE. Uncontrollable energy filled the flock.",
                "visual_description": "Close-up of goats excitedly jumping and twitching while chewing red berries.",
                "embedded_text": "Goats Discovered Coffee"
            },
            {
                "id": 3,
                "duration": 4,
                "narration": "Kaldi took these stimulating fruits to a local monastery, sharing the secret of their energetic power.",
                "visual_description": "Kaldi presents coffee cherries to an elder monk in a dimly lit, ancient stone structure.",
                "embedded_text": "Ancient Power"
            },
            {
                "id": 4,
                "duration": 5,
                "narration": "The monks, fearing the devil's work, cast the berries into the fire. But as they burned, a divine, intoxicating aroma filled the air.",
                "visual_description": "Dramatic shot of red berries being thrown onto glowing embers, creating smoke.",
                "embedded_text": "The Divine Roast"
            },
            {
                "id": 5,
                "duration": 4,
                "narration": "And thus, the ritual was born. Remember the dancing goats every time you savor the magic of your morning brew.",
                "visual_description": "Close-up of steam swirling dramatically off a freshly poured dark espresso.",
                "embedded_text": "Savor the Legend"
            }
        ]
    }

    # Prepare state for tools
    # Voice Generator needs: content_planner_output (for context) and voice/instructions
    # Image Builder needs: prompt_builder_output (which contains optimized prompts)
    # Video Assembler needs: content_planner_output
    
    # We need to mock the "Prompt Builder" output since we are skipping that agent
    # We'll just use the visual descriptions as the "optimized prompts"
    optimized_prompts = []
    voice_instructions = []
    
    for scene in content_plan["scenes"]:
        optimized_prompts.append({
            "scene_id": scene["id"],
            "enhanced_prompt": f"Vertical 9:16 aspect ratio, photorealistic, 4k. {scene['visual_description']}. Text overlay: '{scene['embedded_text']}'"
        })
        voice_instructions.append({
            "scene_id": scene["id"],
            "input": scene["narration"],
            "instructions": "Narration"
        })

    state = {
        "content_planner_output": content_plan,
        "prompt_builder_output": {"optimized_prompts": optimized_prompts}
    }

    ctx = LocalToolContext(state)

    # 2. Generate Images
    print("\n🎨 Generating Images...")
    # Check if images exist
    images_exist = True
    for scene in content_plan["scenes"]:
        if not os.path.exists(f"scene_{scene['id']}_image.jpeg"):
            images_exist = False
            break
    
    if images_exist:
        print("✅ Images already exist locally. Skipping generation.")
        # Load them into context so assembler can find them
        for scene in content_plan["scenes"]:
            filename = f"scene_{scene['id']}_image.jpeg"
            with open(filename, "rb") as f:
                data = f.read()
            ctx.artifacts[filename] = types.Part(inline_data=types.Blob(mime_type="image/jpeg", data=data))
    else:
        try:
            await generate_images(ctx)
            print("✅ Images generated successfully.")
        except Exception as e:
            print(f"❌ Image generation failed: {e}")
            return

    # 3. Generate Audio
    print("\n🎙️ Generating Audio...")
    # Check if audio exists
    audio_exist = True
    for scene in content_plan["scenes"]:
        if not os.path.exists(f"scene_{scene['id']}_narration.mp3"):
            audio_exist = False
            break
            
    if audio_exist:
        print("✅ Audio already exists locally. Skipping generation.")
        # Load them into context so assembler can find them
        for scene in content_plan["scenes"]:
            filename = f"scene_{scene['id']}_narration.mp3"
            with open(filename, "rb") as f:
                data = f.read()
            ctx.artifacts[filename] = types.Part(inline_data=types.Blob(mime_type="audio/mpeg", data=data))
    else:
        try:
            await generate_narrations(ctx, voice="alloy", voice_instructions=voice_instructions)
            print("✅ Audio generated successfully.")
        except Exception as e:
            print(f"❌ Audio generation failed: {e}")
            return

    # 4. Assemble Video
    print("\n🎬 Assembling Video...")
    # Note: VideoAssembler tool signature is assemble_video(tool_context)
    try:
        result = await assemble_video(ctx)
        print(f"\n✅ {result}")
    except Exception as e:
        print(f"❌ Video assembly failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
