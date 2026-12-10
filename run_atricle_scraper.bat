@echo off
cd /d "C:\Users\Juve\Documents\dataset_builder"
call "C:\Users\Juve\Documents\dataset_builder\.venv\Scripts\activate.bat"
python main.py
echo.
echo Press any key to exit...
pause >nul