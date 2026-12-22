@echo off
setlocal
cd /d "%~dp0"
py -3 -m venv .build-venv
if errorlevel 1 goto :fail
call .build-venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r build_requirements.txt
pip install -r requirements.txt
if errorlevel 1 goto :fail
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
pyinstaller --noconfirm --clean --windowed --onedir --name "법률친구 코난" --icon "conan_app_icon.ico" --add-data "conan_app_icon.ico;." --add-data "conan_app_icon.png;." --add-data "update_config.json;." --hidden-import tkinterdnd2 --collect-all openai main.py
if errorlevel 1 goto :fail
if exist vendor\tesseract xcopy /e /i /y vendor\tesseract "dist\법률친구 코난\tesseract" >nul
echo Build complete: dist\법률친구 코난\법률친구 코난.exe
echo Compile ConanSetup.iss with Inno Setup 6.
pause
exit /b 0
:fail
echo Build failed.
pause
exit /b 1
