
@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo       법률친구 코난 - Windows Build
echo ==========================================

echo [1/5] Creating build environment...
py -3 -m venv .build-venv
if errorlevel 1 goto :fail

call .build-venv\Scripts\activate.bat
if errorlevel 1 goto :fail

echo [2/5] Installing dependencies...
python -m pip install --upgrade pip
if errorlevel 1 goto :fail

python -m pip install -r build_requirements.txt
if errorlevel 1 goto :fail

python -m pip install -r requirements.txt
if errorlevel 1 goto :fail

echo [3/5] Cleaning previous build...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo [4/5] Generating branded application icon...\npython generate_brand_icon.py\nif errorlevel 1 goto :fail\n\necho [5/5] Building Conan application...

python -m PyInstaller --noconfirm --clean --windowed --onedir --name "법률친구 코난" --icon "conan_app_icon.ico" --add-data "conan_app_icon.ico;." --add-data "conan_app_icon.png;." --add-data "update_config.json;." --hidden-import tkinterdnd2 --hidden-import fitz --collect-all pymupdf --collect-all openai --collect-all selenium main.py

if errorlevel 1 goto :fail

if exist vendor\tesseract (
    echo Bundling Tesseract...
    xcopy /e /i /y vendor\tesseract "dist\법률친구 코난\tesseract" >nul
)

echo [5/5] Build completed successfully.
echo Output: dist\법률친구 코난\법률친구 코난.exe

if /i not "%GITHUB_ACTIONS%"=="true" (
    echo.
    echo Build completed. Compile ConanSetup.iss with Inno Setup 6.
    pause
)

exit /b 0

:fail
echo.
echo ==========================================
echo BUILD FAILED
echo Please check the error messages above.
echo ==========================================

if /i not "%GITHUB_ACTIONS%"=="true" pause

exit /b 1
