# FoodKcal - Quick Start Guide

## ✅ Project Successfully Installed!

The FoodKcal food detection system has been cloned and configured.

## 🚀 To Run the Server

Open PowerShell in the Foodkcal directory and run:

```powershell
cd "c:\prends\MAHALAKSHMI-CAMSCANNER FOOD DETAILS DETECTION\Foodkcal"
& "C:/Program Files/Python311/python.exe" simple_api.py
```

Or double-click: `start_server.bat`

## 🌐 Access the Application

Once running, open your browser to:
- **http://127.0.0.1:8000** - Web interface to upload food images
- **http://127.0.0.1:8000/health** - Health check endpoint

## 📝 Current Status

✅ Repository cloned  
✅ Dependencies installed (TensorFlow, FastAPI, OpenCV, etc.)  
✅ API server created with web interface  
✅ Detection module configured  

⚠️ **Model weights not loaded** - Running in placeholder mode

## 🔧 To Enable Full Detection

1. Download trained weights from: https://drive.google.com/drive/folders/1n7wocurRnNVZ1vsERi6Vi6C46YQ_lsLY
2. Create folder: `models/`
3. Place weights as: `models/foodkcal.h5`
4. Restart server

## 📦 What's Included

- `simple_api.py` - Standalone API server with embedded web UI
- `detection.py` - Mask R-CNN detection module  
- `telegram_bot/` - Telegram bot integration (requires bot token)
- `Foodkcal.ipynb` - Jupyter notebook for model training/testing
- `requirements.txt` - All Python dependencies

## 🛑 To Stop Server

Press `Ctrl+C` in the terminal running the server

## 📞 Endpoints

- `GET /` - Web interface
- `GET /health` - Server status
- `POST /detect` - Upload image for food detection

---
Generated: November 30, 2025
