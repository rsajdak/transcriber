import assemblyai as aai
import os

aai.settings.api_key = "44091b67b8824f6bab07c0101e3c2154"
aai.settings.http_timeout = 600.0

FILE = "Transcribing/data/2026-02-19.m4a"

if os.path.exists(FILE):
    file_size_mb = os.path.getsize(FILE) / (1024 * 1024)
    print(f"File found: {FILE} ({file_size_mb:.2f} MB)")
else:
    print(f"Error: File not found at {FILE}")
    exit(1)



transcriber = aai.Transcriber()

# Step 1: Upload separately to get a hosted URL
print("Uploading file...")
try:
    upload_url = transcriber.upload_file(FILE)
    print(f"Upload complete. URL: {upload_url}")
except Exception as e:
    print(f"Upload failed: {e}")
    exit(1)
    #

# Step 2: Transcribe from the URL (no re-upload needed)
config = aai.TranscriptionConfig(speech_model=aai.SpeechModel.best, speaker_labels=True)

print("Transcribing (this may take several minutes)...")
try:
    transcript = transcriber.transcribe(upload_url, config=config)
except Exception as e:
    print(f"Transcription failed: {e}")
    exit(1)

for utterance in transcript.utterances:
    print(f"Speaker {utterance.speaker}: {utterance.text}")

