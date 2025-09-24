# 🎙️ Python Real-Time Audio Streamer (Flask + SoundDevice)

This project lets you **capture and broadcast live audio** from your computer’s microphone or virtual audio cable using Python.  
It uses **Flask** for the HTTP server and **sounddevice** for audio capture — so you can stream real-time audio to any device over your local network 🌐.

---

## 🚀 Features

- 🎧 Capture audio from **microphone**, **Stereo Mix**, or **virtual device** (like VoiceMeeter).  
- 📡 Stream audio to **browser**, **VLC**, or any media player over HTTP.  
- 📱 Listen on **phone, tablet, or other computers** via Wi-Fi.  
- 🔁 Runs in the **background** (no console window needed).  
- 🛠️ Auto-detects available input devices.  

---

## 📦 Requirements

Install dependencies before running:

```bash
pip install flask sounddevice numpy
```

Optional (for `.wav` processing):

```bash
pip install wave
```

---

## 🧠 Usage

#### 1. Start the server

```bash
python broadcast.py
```

Or silently in the background (no console):

```bash
pythonw broadcast.py
```

#### 2. Access the web interface

- Open your browser and go to:  
  ```
  http://<your-computer-ip>:5000
  ```
- It will show the current input device and a simple audio player.

---

## 📱 Stream to Your Phone

Make sure your phone is connected to the **same Wi-Fi network**, then:

- Open a browser or VLC on your phone.  
- Enter the network URL of your computer, e.g.:  
  ```
  http://192.168.1.218:5000/audio
  ```
- You can now hear the live audio.

---

## 🛠️ Run in Background

### Windows
- Use `pythonw broadcast.py` to run silently.  
- Or create a **VBS script** to run automatically on startup.

### Linux / macOS
```bash
nohup python3 broadcast.py > log.txt 2>&1 &
```

---

## 🎚️ Notes / Tips

- Use `CHUNK_SIZE = 44100 // 4` or higher for smoother audio.  
- VLC handles the infinite WAV stream better than most browsers.  
- For browser streaming without VLC, consider converting to MP3/OGG or using WebSockets + Web Audio API.

---

## 📜 License

MIT License

