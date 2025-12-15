# FoodKcal Local Setup (Windows)

This repository lacked production bot code; a minimal Telegram bot scaffold has been added under `telegram_bot/`.

## 1. Python Environment
Install Python 3.8 or 3.9 (64-bit). Ensure `python` and `pip` are on PATH.

## 2. Dependencies
From repo root:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```
> If TensorFlow 2.8 fails on your hardware, try `tensorflow==2.10.0` or CPU-only wheels.

## 3. Model Weights
Download trained Mask R-CNN weights from the Google Drive link in the original README and place them at:
```
Foodkcal\models\foodkcal.h5
```
Create the `models` folder if missing.

## 4. Configure Telegram Bot
Copy:
```powershell
Copy-Item telegram_bot\config.example.py telegram_bot\config.py
```
Edit `telegram_bot\config.py` and set `TELEGRAM_BOT_TOKEN` to your bot token from BotFather.

## 5. Run Bot
```powershell
.\.venv\Scripts\Activate.ps1
python telegram_bot\bot_handler.py
```
Send a food image to the bot. If weights are missing you will see a warning.

## 6. Notes
- Calorie estimation is a placeholder until a mapping algorithm and class labels are integrated.
- Adjust `NUM_CLASSES` and class mapping logic inside `bot_handler.py` after adding a proper dataset and label list.
- Original notebook `Foodkcal.ipynb` contains experimentation; execute inside Jupyter after activating the virtual environment.

## 7. Troubleshooting
| Issue | Tip |
|-------|-----|
| TensorFlow install fails | Use `pip install tensorflow==2.10.0` (last supporting Win + CPU) |
| pycocotools fails on Windows | Skip for basic bot; install via `pip install pycocotools` with build tools or use `pip install pycocotools-windows` |
| Bot not responding | Verify token and that no proxy/firewall blocks Telegram |
| Model weights load error | Confirm path and filename, and that file is not corrupted |

## 8. Next Improvements
1. Proper class label mapping & calorie database
2. Portion size estimation from segmentation masks
3. Enhanced error handling & logging

---
Generated helper files to enable local execution given incomplete original repo structure.
