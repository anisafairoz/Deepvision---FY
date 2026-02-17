# DeepVision: Automated Video Analysis for Security Operations

DeepVision is an AI-powered surveillance web platform that detects weapons, suspicious activity, and intrusions in real-time.

## Features
- **Real-time Object Detection**: Uses YOLOv8 to detect persons, weapons, etc.
- **Threat Classification**: Automatically classifies events (Normal, Suspicious, Critical).
- **Dashboard**: Interactive analytics with Heatmaps and Alert logs.
- **Security**: JWT Authentication, Role-based access, and Encrypted data.

## Project Structure
- `backend/`: Flask REST API with YOLO integration.
- `frontend/`: React + Vite application.
- `database/`: SQL schemas.

## Quick Start via Docker (Optional)
...

## Manual Setup

### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```
