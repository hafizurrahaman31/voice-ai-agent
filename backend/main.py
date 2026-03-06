import time
from fastapi import FastAPI
from agent.agent import process_request
from scheduler.appointment_engine import check_availability
from services.language_detection import detect_language
from services.stt import speech_to_text
from fastapi import UploadFile, File
from services.tts import text_to_speech
from fastapi.responses import FileResponse
from memory.redis_memory import save_context, get_context


app = FastAPI()


@app.get("/")
def health():
    return {"status": "Voice AI Agent running"}



import time

@app.post("/chat")
def chat(user_input: str, session_id: str):

    start_total = time.time()

    context = get_context(session_id)

    language = detect_language(user_input)

    # measure agent latency
    start_agent = time.time()
    data = process_request(user_input)
    end_agent = time.time()

    agent_latency = (end_agent - start_agent) * 1000

    save_context(session_id, data)

    slots = check_availability(data["doctor"], data["date"])

    end_total = time.time()
    total_latency = (end_total - start_total) * 1000

    return {
        "language_detected": language,
        "available_slots": slots,
        "agent_latency_ms": agent_latency,
        "total_latency_ms": total_latency
    }


@app.post("/voice")
async def voice_input(file: UploadFile = File(...)):

    audio_path = f"temp_{file.filename}"

    with open(audio_path, "wb") as f:
        f.write(await file.read())

    text = speech_to_text(audio_path)

    return {"transcribed_text": text}

@app.post("/speak")
def speak(text: str):

    audio_file = text_to_speech(text)

    return FileResponse(audio_file, media_type="audio/mpeg")