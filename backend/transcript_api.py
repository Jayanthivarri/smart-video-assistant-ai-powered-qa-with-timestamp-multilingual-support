from youtube_transcript_api import YouTubeTranscriptApi

def YouTubeTranscriptApi.get_transcript(video_id):
    try:
        transcript_list = YouTubeTranscriptApi().list(video_id)

        try:
            transcript = transcript_list.find_transcript(['en'])
        except:
            transcript = next(iter(transcript_list))

        data = transcript.fetch()
        text = " ".join([i.text for i in data])

        return text

    except:
        return None 
