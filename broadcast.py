from flask import Flask, Response, request
import sounddevice as sd
import numpy as np
import io
import wave

app = Flask(__name__)

SAMPLE_RATE = 44100
CHUNK_SIZE = 44100 // 2  # ~0.5 sec chunks
CHANNELS = 1  # 🎙 Most microphones are mono

# 🔎 Utility: find device by index or keyword
def find_input_device(identifier=None):
    devices = sd.query_devices()

    # 1️⃣ If identifier is None → use default input
    if identifier is None:
        return sd.query_devices(kind='input')

    # 2️⃣ If identifier is a digit → use by index
    if str(identifier).isdigit():
        idx = int(identifier)
        if 0 <= idx < len(devices) and devices[idx]['max_input_channels'] > 0:
            return devices[idx]

    # 3️⃣ Else → search by keyword (case-insensitive)
    keyword = str(identifier).lower()
    for dev in devices:
        if dev['max_input_channels'] > 0 and keyword in dev['name'].lower():
            return dev

    return None  # ❌ Not found

# 📦 Get device from environment variable or fallback to default
DEVICE_IDENTIFIER = "B1"  # ← you can change this to index like "2"
device_info = find_input_device(DEVICE_IDENTIFIER)
if not device_info:
    device_info = sd.query_devices(kind='input')
    DEVICE_IDENTIFIER = "default"

DEVICE_NAME = device_info['name']
DEVICE_INDEX = sd.query_devices().index(device_info)

def generate_audio():
    # 🎤 Open microphone stream with selected device
    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype='int16',
        blocksize=CHUNK_SIZE,
        device=DEVICE_INDEX
    ) as stream:
        print(f"🎙 Capturing audio from: [{DEVICE_INDEX}] {DEVICE_NAME}")
        while True:
            data, _ = stream.read(CHUNK_SIZE)
            buffer = io.BytesIO()
            with wave.open(buffer, 'wb') as wf:
                wf.setnchannels(CHANNELS)
                wf.setsampwidth(2)
                wf.setframerate(SAMPLE_RATE)
                wf.writeframes(data.tobytes())
            yield buffer.getvalue()

@app.route("/audio")
def audio_stream():
    return Response(generate_audio(), mimetype="audio/wav")

@app.route("/")
def index():
    return f"""
    <h2>🎤 Microphone Audio Stream</h2>
    <p><strong>Current Input Device:</strong> [{DEVICE_INDEX}] {DEVICE_NAME}</p>
    <audio controls autoplay id="player"></audio>
    <script>
      const player = document.getElementById("player");
      player.src = "/audio";
      //setTimeout(() => player.muted = false, 500);
    </script>
    """

@app.route("/devices")
def list_devices():
    devices = sd.query_devices()
    html = "<h2>🎧 Available Input Devices</h2><ul>"
    for i, d in enumerate(devices):
        if d['max_input_channels'] > 0:
            html += f"<li>[{i}] {d['name']}</li>"
    html += "</ul>"
    return html

if __name__ == "__main__":
    print("✅ Available input devices:")
    for i, d in enumerate(sd.query_devices()):
        if d['max_input_channels'] > 0:
            print(f"[{i}] {d['name']}")
    print(f"\n🎙 Using: [{DEVICE_INDEX}] {DEVICE_NAME}\n")

    app.run(host="0.0.0.0", port=5000, threaded=True)
