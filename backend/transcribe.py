import whisper

model = whisper.load_model("base")

def transcribe_audio(file_path):
    try:
        result = model.transcribe(file_path,task="translate", 
            fp16=False)
        return result.get["text",""]
    except Exception as e:
        return "Error: " + str(e)
