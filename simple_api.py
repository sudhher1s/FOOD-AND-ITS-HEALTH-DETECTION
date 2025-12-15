import logging
import os
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse, HTMLResponse
from PIL import Image
import io

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("foodkcal")

app = FastAPI(title="FoodKcal API", version="0.2.0")

# Simple HTML interface
HTML_CONTENT = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>FoodKcal Detection</title>
<style>
body {font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px;}
h1 {color: #2c3e50;}
.upload-section {background: #ecf0f1; padding: 30px; border-radius: 8px; margin: 20px 0;}
button {background: #3498db; color: white; padding: 12px 30px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px;}
button:hover {background: #2980b9;}
#result {margin-top: 20px; padding: 20px; background: #fff; border-left: 4px solid #3498db; display: none;}
.success {color: #27ae60;}
.error {color: #e74c3c;}
</style>
</head>
<body>
<h1>🍎 FoodKcal - Food Detection Demo</h1>
<div class="upload-section">
  <h3>Upload Food Image</h3>
  <form id="uploadForm">
    <input type="file" id="fileInput" accept="image/*" required style="margin: 10px 0;">
    <br><button type="submit">Analyze Food</button>
  </form>
</div>
<div id="result"></div>
<script>
document.getElementById('uploadForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  const fileInput = document.getElementById('fileInput');
  const resultDiv = document.getElementById('result');
  
  if (!fileInput.files.length) return;
  
  resultDiv.innerHTML = '<p>Analyzing image...</p>';
  resultDiv.style.display = 'block';
  
  const formData = new FormData();
  formData.append('file', fileInput.files[0]);
  
  try {
    const response = await fetch('/detect', {method: 'POST', body: formData});
    const data = await response.json();
    
    if (data.success) {
      resultDiv.innerHTML = `
        <h3 class="success">✅ Detection Complete</h3>
        <p><strong>Detected Items:</strong> ${data.classes.join(', ') || 'None'}</p>
        <p><strong>Estimated Calories:</strong> ${data.estimated_calories} kcal</p>
        <p><strong>Note:</strong> ${data.notes}</p>
      `;
    } else {
      resultDiv.innerHTML = `
        <h3 class="error">⚠️ Detection Issue</h3>
        <p>${data.message}</p>
      `;
    }
  } catch (error) {
    resultDiv.innerHTML = `<h3 class="error">Error:</h3><p>${error.message}</p>`;
  }
});
</script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def index():
    return HTML_CONTENT

@app.get("/health")
def health():
    return {"status": "ok", "message": "FoodKcal API is running"}

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        from detection import get_detector
        detector = get_detector()
        result = detector.detect(image)
        
        logger.info(f"Detection: {result.classes}, {result.calories} kcal")
        
        if not result.classes:
            return JSONResponse({
                "success": False,
                "message": result.notes
            })
        
        return {
            "success": True,
            "classes": result.classes,
            "estimated_calories": result.calories,
            "confidence": result.confidence if result.confidence else [],
            "notes": result.notes
        }
    except Exception as e:
        logger.error(f"Detection error: {e}", exc_info=True)
        return JSONResponse({"success": False, "message": f"Error: {str(e)}"}, status_code=500)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
