@echo off
setlocal
set "APP=%~dp0run_windows.bat"
schtasks /Create /TN "AC LEGAL MANAGER" /SC ONLOGON /RL LIMITED /TR "\"%APP%\"" /F
echo 로그인 시 AC LEGAL MANAGER 자동 실행 작업을 등록했습니다.
echo 자동실행은 앱을 실행할 뿐이며, Windows 로그인 비밀번호 보호를 대체하지 않습니다.
pause
