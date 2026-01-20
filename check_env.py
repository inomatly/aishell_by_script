import subprocess, shutil

pwsh = shutil.which("pwsh") or "pwsh"

ps_command = r"""
$OutputEncoding = [Text.UTF8Encoding]::new()
[Console]::OutputEncoding = [Text.UTF8Encoding]::new()

Write-Host "=== PSVersion ==="
$PSVersionTable.PSVersion

Write-Host "=== PSModulePath ==="
$env:PSModulePath

Write-Host "=== PSReadLine (ListAvailable) ==="
Get-Module -ListAvailable PSReadLine | Select Name, Version, ModuleBase | Sort-Object Version

Write-Host "=== PSReadLine (Loaded) ==="
Get-Module PSReadLine | Select Name, Version
"""

cmd = [pwsh, "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps_command]

r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("STDOUT:\n", r.stdout)
print("STDERR:\n", r.stderr)
