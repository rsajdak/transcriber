import assemblyai as aai
import os

aai.settings.api_key = "44091b67b8824f6bab07c0101e3c2154"
aai.settings.http_timeout = 600.0

FILE = "data/2026-04-08.qta"

if os.path.exists(FILE):
    file_size_mb = os.path.getsize(FILE) / (1024 * 1024)
    print(f"File found: {FILE} ({file_size_mb:.2f} MB)")
else:
    print(f"Error: File not found at {FILE}")
    exit(1)



transcriber = aai.Transcriber()

config = aai.TranscriptionConfig(speech_model=aai.SpeechModel.best, speaker_labels=True)

print("Transcribing (this may take several minutes)...")
try:
    transcript = transcriber.transcribe(FILE, config=config)
except Exception as e:
    print(f"Transcription failed: {e}")
    exit(1)

if transcript.status == aai.TranscriptStatus.error:
    print(f"Transcription error: {transcript.error}")
    exit(1)

if not transcript.utterances:
    print("No utterances found (speaker labels may be unavailable).")
    print(transcript.text)
else:
    for utterance in transcript.utterances:
        print(f"Speaker {utterance.speaker}: {utterance.text}")

