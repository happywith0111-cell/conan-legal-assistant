# Windows 설치형 및 자동 업데이트

## Windows에서 설치 파일 만들기
1. Windows 10/11 PC에 Python 3.11 이상과 Inno Setup 6을 설치합니다.
2. OCR까지 내장하려면 Tesseract Windows 배포본을 `vendor\\tesseract\\`에 넣습니다. `tesseract.exe`와 `tessdata\\kor.traineddata`, `tessdata\\eng.traineddata`가 필요합니다.
3. `build_windows.bat`을 실행합니다.
4. `dist\\법률친구 코난\\법률친구 코난.exe`를 실행해 테스트합니다.
5. `ConanSetup.iss`를 Inno Setup Compiler로 열어 Compile합니다.
6. `installer_output`에 Setup.exe가 생성됩니다.

## 자동 업데이트 서버 설정
`update_config.json`의 `manifest_url`을 실제 HTTPS JSON 주소로 바꿉니다. JSON 예시는 아래와 같습니다.

```json
{"version":"2.2.1","download_url":"https://your-domain.example/releases/ConanLegalAssistant_v2.2.1.zip","sha256":"64자리 SHA-256"}
```

업데이트 ZIP은 최상위 폴더 `법률친구 코난/` 아래에 새 빌드의 모든 프로그램 파일을 포함합니다. `data/` 폴더는 넣지 않습니다. `make_release_zip.py`가 ZIP과 해시가 포함된 `latest.json`을 만듭니다. `download_url`을 실제 배포 URL로 수정한 뒤 두 파일을 HTTPS 서버에 게시합니다.

## 데이터 보호
설치형 실행 시 사건 DB와 증거자료는 `%LOCALAPPDATA%\\ConanLegalAssistant\\data`에 저장되며 프로그램 업데이트 파일과 분리됩니다. 앱 파일만 교체하므로 정상 업데이트 시 사건자료는 유지됩니다. API 키는 기존 Windows 자격 증명 저장소를 사용합니다.

## 배포 전 검증 필수
Windows에서 설치/실행, OCR 한글 인식, 드래그앤드롭, 클립보드, API 연결, 기존 데이터 이관, 업데이트 후 데이터 보존, 잘못된 해시 차단을 테스트해야 합니다. 현재 작업 컨테이너에서는 Windows EXE 및 Setup.exe를 직접 컴파일할 수 없으며, 실제 HTTPS 업데이트 서버도 아직 연결되지 않았습니다.
