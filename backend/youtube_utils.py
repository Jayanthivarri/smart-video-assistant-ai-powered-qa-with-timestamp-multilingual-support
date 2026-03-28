from pytube import YouTube

def download_audio(url):
    yt = YouTube(url)
    stream = yt.streams.filter(only_audio=True).first()
    file=stream.download()
    return file