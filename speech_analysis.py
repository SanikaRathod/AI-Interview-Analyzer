# speech_analysis.py
import speech_recognition as sr
from textblob import TextBlob

def listen_answer(max_seconds=12):
    r = sr.Recognizer()
    text = ""
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.6)
        try:
            audio = r.listen(source, phrase_time_limit=max_seconds)
            text = r.recognize_google(audio)
        except:
            pass
    return text.lower()

def analyze_speech(text):
    """
    Returns text, tone, and word count
    """
    if not text:
        return "", "Neutral", 0

    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        tone = "Positive"
    elif polarity < 0:
        tone = "Negative"
    else:
        tone = "Neutral"

    word_count = len(text.split())
    return text, tone, word_count