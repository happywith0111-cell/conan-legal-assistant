@echo off
cd /d "%~dp0"
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
echo.
echo 설치 완료. 한국어 OCR은 Tesseract OCR 및 kor 언어팩을 별도 설치해야 합니다.
pause
