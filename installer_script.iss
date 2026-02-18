; Gemy AI Assistant Installer Script
; Creates a professional Windows installer

#define MyAppName "Gemy AI Assistant"
#define MyAppVersion "1.0"
#define MyAppPublisher "Your Name"
#define MyAppExeName "Gemy.exe"

[Setup]
AppId={{A1B2C3D4-E5F6-7890-ABCD-EF1234567890}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\Gemy
DefaultGroupName={#MyAppName}
AllowNoIcons=yes
OutputDir=installer
OutputBaseFilename=GemySetup
SetupIconFile=gemy_icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
Name: "startup"; Description: "Start Gemy automatically when Windows starts"; GroupDescription: "Startup Options:"; Flags: checkedonce

[Files]
Source: "dist\Gemy.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "FEATURES.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "WAKE_WORD_GUIDE.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "Gemy AI Assistant"; ValueData: """{app}\{#MyAppExeName}"""; Flags: uninsdeletevalue; Tasks: startup

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[Code]
procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
  begin
    MsgBox('Gemy AI Assistant installed successfully!' + #13#10 + #13#10 + 
           'Features:' + #13#10 +
           '• Say "Hey Gemy" to activate voice assistant' + #13#10 +
           '• AI chat with voice input/output' + #13#10 +
           '• System control and automation' + #13#10 +
           '• Productivity tracking' + #13#10 +
           '• Music control' + #13#10 +
           '• Habit tracking' + #13#10 + #13#10 +
           'Check the documentation in the installation folder for more info!',
           mbInformation, MB_OK);
  end;
end;
