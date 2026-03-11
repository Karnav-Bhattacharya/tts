from kokoro import KPipeline
import sounddevice as sd
import queue
import threading

pipeline = KPipeline(lang_code="a")

speech_queue = queue.Queue()


def audio_worker():
    while True:
        text = speech_queue.get()

        generator = pipeline(text, voice="af_heart")

        for _, _, audio in generator:
            sd.play(audio, 24000)
            sd.wait()

        speech_queue.task_done()


threading.Thread(target=audio_worker, daemon=True).start()


def speak(text):
    speech_queue.put(text)