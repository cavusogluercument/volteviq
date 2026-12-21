$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
py -3.12 -m venv .venv
if ($LASTEXITCODE -ne 0) { throw 'Python 3.12 is required' }
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
& $python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
$shell = New-Object -ComObject WScript.Shell
$link = $shell.CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Voltrivex Studio.lnk'))
$link.TargetPath = $python
$link.Arguments = '-m streamlit run "' + (Join-Path $PSScriptRoot 'app.py') + '" --server.address 127.0.0.1'
$link.WorkingDirectory = $PSScriptRoot
$link.Save()
Write-Host 'Installation complete. Keep this folder in place.'
