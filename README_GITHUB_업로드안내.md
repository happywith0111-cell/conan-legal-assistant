# 법률친구 코난 - GitHub 배포 저장소 준비

저장소: https://github.com/happywith0111-cell/conan-legal-assistant

## 중요: 공개 저장소 주의
- 실제 사건 DB, 증거 이미지/PDF, 고객 개인정보, API 키, `.env` 파일은 절대 업로드하지 마세요.
- `data/`, `evidence/`, `*.db`, `.env`는 `.gitignore`로 제외합니다.
- 이 저장소는 공개 상태이므로 앱 소스코드도 공개됩니다. 소스 비공개가 필요하면 저장소를 Private로 바꾼 뒤 사용하세요.
- API 키는 GitHub Secrets나 소스코드에 넣지 않습니다. 사용자가 프로그램의 AI/API 설정에서 각자 입력하며 Windows 자격 증명 저장소에 저장됩니다.

## 현재 AI 기능
- OpenAI API 사용은 `openai` Python 패키지와 Responses API를 사용합니다.
- 최초 실행 후 설정 > AI/API 설정에서 OpenAI API 키를 입력하고 저장한 뒤 '연결 테스트'를 실행해야 합니다.
- ChatGPT 구독과 OpenAI API 결제는 별도입니다. API 사용량은 OpenAI API 계정에 과금됩니다.
- 이 패키지는 API 키를 포함하지 않으며, API 연결 성공은 사용자의 유효한 키·결제/사용한도·모델 접근 권한에 달려 있습니다.
- 기본 모델은 앱에 설정된 `gpt-5.5`입니다. 계정에서 사용할 수 있는 모델명을 API 설정에서 선택하세요.

## 첫 배포 절차
1. GitHub 저장소에 이 패키지의 파일과 `.github` 폴더를 업로드합니다.
2. GitHub 저장소 Settings > General > Features에서 Issues 등은 필요에 따라 설정합니다.
3. Settings > Actions > General > Workflow permissions에서 `Read and write permissions`를 선택하고 Save합니다.
4. 저장소 Actions 탭에서 workflow가 보이는지 확인합니다.
5. 첫 버전은 Actions workflow_dispatch로 실행해도 되지만, 실제 Release 태그는 소스 버전과 일치해야 합니다. 현재 준비본은 `2.2.1`이므로 `v2.2.1` 태그로 배포합니다.
6. 가장 간단한 방법은 GitHub Desktop으로 저장소를 Clone하고 이 폴더의 파일을 복사한 뒤 Commit/Push 하는 것입니다. 이후 `git tag v2.2.1`, `git push origin v2.2.1`로 자동 빌드/배포를 시작합니다.

## 자동 업데이트
앱의 `update_config.json`은 다음 manifest 주소를 사용합니다.
`https://raw.githubusercontent.com/happywith0111-cell/conan-legal-assistant/main/latest.json`

GitHub Actions가 Release ZIP과 SHA-256이 포함된 `latest.json`을 만들고 Release에 게시합니다.
GitHub Actions가 Release ZIP을 게시한 뒤 `latest.json`을 main 브랜치에 자동 커밋하므로 앱의 업데이트 확인 주소가 최신 버전을 가리킵니다.

## Windows 빌드
- Windows runner에서 PyInstaller로 앱을 빌드하고 Inno Setup으로 설치 파일을 생성합니다.
- OCR을 설치 패키지에 내장하려면 `vendor/tesseract/`에 Windows Tesseract 배포본과 `tessdata/kor.traineddata`, `eng.traineddata`를 넣어야 합니다. 해당 바이너리는 이 저장소에 포함하지 않았습니다.
- GitHub Actions의 빌드는 실제 Windows 환경에서 수행됩니다. 로컬 PC에서 빌드하려면 Python 3.11+, Inno Setup 6, 필요한 Tesseract 파일이 필요합니다.
