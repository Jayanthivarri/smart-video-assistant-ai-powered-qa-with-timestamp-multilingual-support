from youtube_transcript_api import YouTubeTranscriptApi

def get_transcript(video_id):
    transcript_list = YouTubeTranscriptApi().list(video_id)

    try:
        transcript = transcript_list.find_manually_created_transcript(['en', 'hi'])
    except:
        transcript = transcript_list.find_generated_transcript(['en', 'hi'])

    data = transcript.fetch()
    text = " ".join([i.text for i in data])

    return text