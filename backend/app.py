from fastapi import FastAPI
from pydantic import BaseModel
from youtube_transcript_api import YouTubeTranscriptApi
from translator import translate_to_english
from fastapi import HTTPException
from auth import create_access_token
#from qa_system import get_answer
from llm import get_answer
from fastapi import Depends
from auth import verify_token
from database import SessionLocal
from models import User
from youtube_utils import download_audio
from transcribe import transcribe_audio


app = FastAPI()

class VideoRequest(BaseModel):
    url: str

class QuestionRequest(BaseModel):
    question: str
    context: str

class LoginRequest(BaseModel):
    username: str
    password: str

def extract_video_id(url):
    if "youtu.be" in url:
        return url.split("/")[-1].split("?")[0]
    elif "youtube.com" in url:
        return url.split("v=")[-1].split("&")[0]
    return url

@app.get("/")  
def home():
    return {"message": "Backend running ✅"}

@app.post("/process")
def process_video(request: VideoRequest,user: dict = Depends(verify_token)):
    try:
        video_id = extract_video_id(request.url)
        text = get_transcript(video_id)

        if not text:
            audio_file = download_audio(request.url)
            text = transcribe_audio(audio_file)

        text = translate_to_english(text)
        return {"transcript": text}

    except Exception as e:
        return {"transcript": "Error: " + str(e)}


@app.post("/ask")
def ask_question(request: QuestionRequest, user: dict = Depends(verify_token)):
    try:
        if not request.context:
            raise HTTPException(status_code=400, detail="No transcript available")

        answer = get_answer(request.question, request.context)
        return {"answer": answer}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/login")
def login(request: LoginRequest):
    db = SessionLocal()
    try:
        user = db.query(User).filter(
        User.username == request.username,
        User.password == request.password).first()

        if user:
            token = create_access_token({"user": user.username})
            return {"access_token": token}
        else:
            raise HTTPException(status_code=401, detail="Invalid credentials")
    finally:
        db.close()

@app.post("/register")
def register(request: LoginRequest):
    db = SessionLocal()
    try:
        existing_user = db.query(User).filter(User.username == request.username).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="User already exists")
        user = User(username=request.username, password=request.password)
        db.add(user)
        db.commit()
        return {"message": "User created successfully"}

    finally:
        db.close()
