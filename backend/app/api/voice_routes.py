from fastapi import APIRouter
from pydantic import BaseModel

from app.agent.ai_agent import process_user_input
from app.speech.text_to_speech import generate_voice

router = APIRouter()

class VoiceRequest(BaseModel):
    text: str
    user_id: str

@router.post("/voice")
async def voice_agent(request: VoiceRequest):

    response_text = process_user_input(
        request.user_id,
        request.text
    )

    audio_file = generate_voice(response_text)

    return {
        "text_response": response_text,
        "audio_file": audio_file
    }