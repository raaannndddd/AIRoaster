# 🔥 RoastBot

A playful web app that roasts your photos using computer vision and AI. 

## Features

- **Computer Vision**: MediaPipe + OpenCV for face/expression/scene analysis
- **AI Roasts**: OpenAI GPT generates witty, situational humor
- **Safety**: Filters block protected traits and hate speech
- **MVP Architecture**: FastAPI backend, simple HTML frontend

## Quick Start

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.template .env
# Add OPENAI_API_KEY to .env
uvicorn app.main:app --reload
```

### Frontend
Open `frontend/index.html` in browser. Update `API_URL` if needed.

## API

`POST /upload` - Upload image, returns roast and features.

## Safety

Filters exclude: race, gender, disability, religion, body shape, age references, slurs.
Roasts focus on situational humor only (lighting, poses, settings).

## Run Ollama
```bash
ollama pull llama3.1
ollama serve