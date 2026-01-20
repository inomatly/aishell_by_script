import subprocess
import shutil

prompt = r"C:\Users\tamag\Downloads に今日の日付のファイルを作成してください。"

pwsh = shutil.which("pwsh") or "pwsh"

ps_command = rf"""
$OutputEncoding = [Text.UTF8Encoding]::new()
[Console]::OutputEncoding = [Text.UTF8Encoding]::new()

Import-Module PSReadLine -MinimumVersion 2.4.3 -ErrorAction Stop
Import-Module AIShell -ErrorAction Stop

# ★ channel を作る（AIShell を起動）
Start-AIShell | Out-Null

# ★ channel ができるまで少し待つ（最初だけ必要なことがある）
Start-Sleep -Milliseconds 800

Invoke-AIShell -Query '{prompt.replace("'", "''")}'
"""

cmd = [pwsh, "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps_command]

result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("STDOUT:\n", result.stdout)
print("STDERR:\n", result.stderr)
