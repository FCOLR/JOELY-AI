[Setup]
AppId=JoelyAI
AppName=JOELY AI
AppVersion=0.3
DefaultDirName={localappdata}\Programs\JoelyAI
DefaultGroupName=JOELY AI
PrivilegesRequired=lowest
OutputDir=output
OutputBaseFilename=JOELY-AI-v0.3-Windows-Setup
Compression=lzma2
SolidCompression=yes
[Files]
Source: "dist\JOELY AI.exe"; DestDir: "{app}"; Flags: ignoreversion
[Icons]
Name: "{group}\JOELY AI"; Filename: "{app}\JOELY AI.exe"
Name: "{userdesktop}\JOELY AI"; Filename: "{app}\JOELY AI.exe"
[Run]
Filename: "{app}\JOELY AI.exe"; Description: "Launch JOELY AI"; Flags: nowait postinstall skipifsilent
