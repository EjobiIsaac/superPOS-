[Setup]
AppName=Savvy SuperPOS
AppVersion=1.0.0
AppPublisher=Savvy Soft Technologies
AppPublisherURL=https://savvysoft.ug
DefaultDirName={autopf}\Savvy SuperPOS
DefaultGroupName=Savvy SuperPOS
OutputDir=release
OutputBaseFilename=SavvySuperPOS_Setup
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\SavvySuperPOS.exe
Compression=lzma2/ultra64
SolidCompression=yes
PrivilegesRequired=admin
DisableProgramGroupPage=yes

[Tasks]
Name: "desktopicon"; Description: "Create a &Desktop shortcut"; GroupDescription: "Additional icons:"

[Files]
Source: "dist\SavvySuperPOS\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Savvy SuperPOS"; Filename: "{app}\SavvySuperPOS.exe"; IconFilename: "{app}\SavvySuperPOS.exe"
Name: "{autodesktop}\Savvy SuperPOS"; Filename: "{app}\SavvySuperPOS.exe"; IconFilename: "{app}\SavvySuperPOS.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\SavvySuperPOS.exe"; Description: "Launch Savvy SuperPOS"; Flags: nowait postinstall skipifsilent
