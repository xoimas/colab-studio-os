@echo off
title Colab Studio OS — One-Click Windows Installer
echo ====================================================
echo   Colab Studio OS — One-Click Setup
echo ====================================================
cd /d "%~dp0"

if exist requirements.txt (
  echo [1/3] Installing optional local requirements...
  pip install -q -r requirements.txt
) else (
  echo [1/3] Zero dependencies required (100%% Python standard library).
)

echo [2/3] Creating Desktop shortcuts (Colab Studio OS + Setup Colab MCP)...
powershell -NoProfile -Command "$pyw=(Get-Command pythonw -EA SilentlyContinue).Source; if(-not $pyw){$pyw=(Get-Command python).Source}; $py=(Get-Command python).Source; $w=New-Object -ComObject WScript.Shell; foreach($d in @(\"$env:USERPROFILE\Desktop\",\"$env:USERPROFILE\OneDrive\Desktop\")){ if(Test-Path $d){ $s=$w.CreateShortcut(\"$d\Colab Studio OS.lnk\"); $s.TargetPath=$pyw; $s.Arguments='\"%~dp0launcher.py\"'; $s.WorkingDirectory='%~dp0'; $s.IconLocation='shell32.dll,15'; $s.Save(); $m=$w.CreateShortcut(\"$d\Setup Colab MCP.lnk\"); $m.TargetPath=$py; $m.Arguments='\"%~dp0setup_mcp.py\"'; $m.WorkingDirectory='%~dp0'; $m.IconLocation='shell32.dll,21'; $m.Save() } }"

echo [3/3] Configuring MCP for Antigravity, Claude Desktop, and Codex CLI...
python setup_mcp.py

echo.
echo Done! Double-click "Colab Studio OS" on your Desktop to launch.
pause
