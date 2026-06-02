@echo off
REM Script untuk menjalankan Dash App di Windows

cd /D %~dp0

REM Activate venv
call venv\Scripts\activate.bat

echo.
echo * Virtual environment activated
echo * Starting Dash app...
echo * Visit: http://localhost:8050
echo * Press Ctrl+C to stop
echo.

python dash_app.py
