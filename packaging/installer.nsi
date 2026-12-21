Unicode True
!include "MUI2.nsh"
!ifndef VERSION
!define VERSION "1.0.0-rc.4"
!endif
!ifndef PAYLOAD
!define PAYLOAD "..\dist\Volteviq"
!endif
!ifndef OUTPUT
!define OUTPUT "..\dist\Volteviq-Setup.exe"
!endif
Name "Volteviq Studio ${VERSION}"
OutFile "${OUTPUT}"
InstallDir "$LOCALAPPDATA\Volteviq Studio"
InstallDirRegKey HKCU "Software\Volteviq" "InstallDir"
RequestExecutionLevel user
SetCompressor /SOLID lzma
!define MUI_ABORTWARNING
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Turkish"
!insertmacro MUI_LANGUAGE "English"
Section "Volteviq Studio" SEC_MAIN
  SetShellVarContext current
  SetOutPath "$INSTDIR"
  File /r "${PAYLOAD}\*"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  CreateShortCut "$SMPROGRAMS\Volteviq Studio.lnk" "$INSTDIR\Volteviq.exe"
  CreateShortCut "$DESKTOP\Volteviq Studio.lnk" "$INSTDIR\Volteviq.exe"
  WriteRegStr HKCU "Software\Volteviq" "InstallDir" "$INSTDIR"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\Volteviq" "DisplayName" "Volteviq Studio"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\Volteviq" "DisplayVersion" "${VERSION}"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\Volteviq" "UninstallString" '$"$INSTDIR\Uninstall.exe$"'
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\Volteviq" "NoModify" 1
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\Volteviq" "NoRepair" 1
SectionEnd
Section "Uninstall"
  SetShellVarContext current
  Delete "$SMPROGRAMS\Volteviq Studio.lnk"
  Delete "$DESKTOP\Volteviq Studio.lnk"
  Delete "$INSTDIR\Volteviq.exe"
  RMDir /r "$INSTDIR\_internal"
  Delete "$INSTDIR\Uninstall.exe"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\Volteviq"
  DeleteRegKey HKCU "Software\Volteviq"
  RMDir "$INSTDIR"
  ; Never remove the separate project and catalogue data directories.
SectionEnd
