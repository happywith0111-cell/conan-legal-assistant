@echo off
setlocal
cd /d "%~dp0"

echo [1/5] Creating build environment...
py -3 -m venv .build-venv
if errorlevel 1 goto :fail

call .build-venv\Scripts\activate.bat
if errorlevel 1 goto :fail

echo [2/5] Installing build tools and app dependencies...
python -m pip install --upgrade pip
if errorlevel 1 goto :fail
python -m pip install -r build_requirements.txt
if errorlevel 1 goto :fail
python -m pip install -r requirements.txt
if errorlevel 1 goto :fail

echo [3/5] Cleaning previous build output...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo [4/5] Building Conan...
python -m PyInstaller --noconfirm --clean --windowed --onedir --name "법률친구 코난" --icon "conan_app_icon.ico" --add-data "conan_app_icon.ico;." --add-data "conan_app_icon.png;." --add-data "update_config.json;." --hidden-import tkinterdnd2 --collect-all openai main.py
if errorlevel 1 goto :fail

if exist vendor\tesseract (
    echo Bundling local Tesseract runtime...
    xcopy /e /i /y vendor\tesseract "dist\법률친구 코난\tesseract" >nul
)

echo [5/5] Build complete.
echo Output: dist\법률친구 코난\법률친구 코난.exe
if /i not "%GITHUB_ACTIONS%"=="true" (
    echo Compile ConanSetup.iss with Inno Setup 6 to create the installer.
    pause
)
exit /b 0

:fail
echo.
echo BUILD FAILED. Review the error above.
if /i not "%GITHUB_ACTIONS%"=="true" pause
exit /b 1
