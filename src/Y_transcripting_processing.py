import re

from youtube_transcript_api import YouTubeTranscriptApi


def get_video_id(url):
    pattern=r'https:\/\/www\.youtube\.com\/watch\?v=([a-zA-Z0-9_-]{11})'
    match=re.search(pattern, url)
    return match.group(1) if match else None

def get_transcript(url):
    v_id=get_video_id(url)
    yt_api=YouTubeTranscriptApi()

    transcripts=yt_api.list(v_id)
    transcript=""

    for t in transcripts:
        if t.language_code=='en':
            if t.is_generated:
                if len(transcript)==0:   # If no transcript has been set yet, use the auto-generated one
                    transcript=t.fetch()
            else:
                transcript=t.fetch()   # If a manually created transcript is found, use it (overrides auto-generated)
                break
    return transcript if transcript else None

def process(transcript):
    txt=""
    for t in transcript:
        try:
            txt+= f"Text: {t.text} start: {t.start}\n"
        except KeyError:
            pass
    return  txt

# url = "https://www.youtube.com/watch?v=9ao4FEaDGhQ&list=RDMME5VMZqgVzRo&index=2"
# transcript=get_transcript(url)
# processed_transcript=process(transcript)
# print(processed_transcript)
