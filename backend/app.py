from fastapi import FastAPI
from pydantic import BaseModel
from transcript_api import get_transcript
from translator import translate_to_english
#from qa_system import get_answer
from llm import get_answer


app = FastAPI()

class VideoRequest(BaseModel):
    url: str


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
def process_video(request: VideoRequest):
    try:
        video_id = extract_video_id(request.url)
        text = get_transcript(video_id)

        if not text:
            return {"transcript": "No captions available for this video"}

        text = translate_to_english(text)
        return {"transcript": text}

    except Exception as e:
        return {"transcript": "Error: " + str(e)}

class QuestionRequest(BaseModel):
    question: str
    context: str

@app.post("/ask")
def ask_question(request: QuestionRequest):
    answer = get_answer(request.question, request.context)
    return {"answer": answer}