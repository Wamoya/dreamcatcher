from faster_whisper import WhisperModel

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8",
    cpu_threads=4
)

keywords = input("Enter keywords to search for (comma-separated): ").strip().split(",")

segments, info = model.transcribe("target/sample-speech-1m.mp3", beam_size=5)

print("Detected language '%s' with probability %f" % (info.language, info.language_probability))

transcript = [(segment.start, segment.end, segment.text) for segment in segments]
for start, end, text in transcript:
    if any(keyword.strip().lower() in text.lower() for keyword in keywords):
        print(f"[{start:.2f}s -> {end:.2f}s] {text.strip()}")