#define MyAppName "법률친구 코난"
#ifndef MyAppVersion
#define MyAppVersion "2.4.6"
#endif
#define MyAppExeName "법률친구 코난.exe"
[Setup]
AppId={{9C4A9F24-1D23-4D75-9F5E-CA0E1E6A2200}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher=법률친구 코난
DefaultDirName={localappdata}\Programs\ConanLegalAssistant
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
OutputDir=installer_output
OutputBaseFilename=ConanLegalAssistant_Setup_v{#MyAppVersion}
SetupIconFile=conan_app_icon.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
PrivilegesRequired=lowest
ArchitecturesInstallIn64BitMode=x64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
[Files]
Source: "dist\법률친구 코난\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
[Tasks]
Name: "desktopicon"; Description: "바탕화면 바로가기 만들기"; GroupDescription: "추가 아이콘:"
[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon
[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "법률친구 코난 실행"; Flags: nowait postinstall skipifsilent
