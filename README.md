# Realtime LLM → TTS Pipeline

A minimal real-time pipeline that streams LLM tokens and converts them to speech.

## Features

* Streaming LLM tokens
* Sentence-level TTS generation
* Real-time WebSocket communication
* Queue-based audio playback (prevents overlapping speech)

## Stack

Frontend

* React
* Vite

Backend

* FastAPI
* WebSockets
* llama.cpp server

TTS

* Kokoro TTS
* sounddevice

---

## Architecture

```
React UI
   ↓ websocket
FastAPI backend
   ↓
llama.cpp server
   ↓ token stream
chunker.py
   ↓ sentences
tts.py
   ↓ audio queue
speaker
```

---

## Setup

### 1. Clone repo

```
git clone https://github.com/YOUR_USERNAME/tts_time_pass.git
cd tts_time_pass
```

---

### 2. Install backend dependencies

```
pip install fastapi uvicorn requests sounddevice kokoro
```

---

### 3. Install frontend dependencies

```
cd frontend
npm install
```

---

### 4. Run llama.cpp server

```
./llama-server \
-m models/qwen2.5-7b-instruct-q4_k_m.gguf \
--port 8000
```

---

### 5. Run backend

```
cd backend
uvicorn main:app --reload --port 8001
```

---

### 6. Run frontend

```
cd frontend
npm run dev
```

Open:

```
http://localhost:5173
```

---

## Current Limitations

* Sentence-level speech latency
* No microphone input yet
* No conversation memory
* And many more 😩
---

## Future Improvements

* Streaming phoneme synthesis
* microphone → speech-to-text
* full duplex voice assistant
* GPU inference

---

But we don't need hardware accelerators to implement this.