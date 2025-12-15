$host.UI.RawUI.WindowTitle = "FoodKcal API Server"
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   FoodKcal Food Detection API Server  " -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting server on http://localhost:8000" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

Set-Location "c:\prends\MAHALAKSHMI-CAMSCANNER FOOD DETAILS DETECTION\Foodkcal"

& "C:/Program Files/Python311/python.exe" simple_api.py

Write-Host ""
Write-Host "Server stopped." -ForegroundColor Red
Read-Host "Press Enter to exit"
