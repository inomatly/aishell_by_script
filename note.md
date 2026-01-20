AIShell

Powershell7.5を使用。

基本的には対話的。

Pythonから呼ぶなら？

```powershell
aish "このコードのバグを見つけて修正してください: Get-Process | Where-Object { $_.CPU -gt 100 }"
Welcome to AI Shell! We’re excited to have you explore our Public Preview. Documentation is available at
aka.ms/AIShell-Docs, and we’d love to hear your thoughts - share your feedback with us at aka.ms/AIShell-Feedback.

Please select an AI agent to use:
(You can switch to another agent later by typing @<agent name>)

> openai-gpt
  azure
```

コマンドライン実行をするとき、モデルを設定をしておく必要がある。じゃないと聞かれる。

> C:\Users\<USER>\.aish

に設定ファイルを作る。

```json
{
  "DefaultAgent": "openai-gpt"
}
```

あとはこれでOK.

```py
import subprocess

prompt = "Hello!"
cmd = ["aish", prompt]
result = subprocess.run(cmd, capture_output=True, text=True)
print(result.stdout)
```

呼ぶだけでOK.



# その他

コマンドライン呼び出し

```powershell
> aish
AI Shell
1.0.0-preview.8

Using the agent openai-gpt:
Active GPT: ps-gpt4o. A GPT instance with expertise in PowerShell scripting and command line utilities. Use gpt-4o running
in OpenAI.

Run  /help  for more instructions.

@openai-gpt> exit()

  It looks like you're trying to exit a session or a script. If you're in a PowerShell session and want to exit, you can use the following command:

    exit

  If you're running a PowerShell script and want to exit the script at a certain point, you can also use  exit  followed by
 an optional exit code:

    exit 0

  The exit code  0  typically indicates successful completion, while any non-zero value can indicate an error.

@openai-gpt> exit
Do you mean to run the command  /exit  instead? [y/n] (y): y
PS C:\Users\tamag\OneDrive\ドキュメント\tech\AIShell_script>

```

AIShell呼び出し

```powershell
Start-AIShell
```

![Shell](./AIShell.png)

# 謎

エージェントなんなのにこれができない。

```powershell
aish "C:\Users\tamag\Downloadsに今日の日付が名前になっているyyyymmdd.txtを作成してください。"

  以下のPowerShellスクリプトを使用して、 C:\Users\tamag\Downloads に今日の日付が名前になっている yyyymmdd.txt ファイルを作成できます。

    $today = Get-Date -Format "yyyyMMdd"
    $filePath = "C:\Users\tamag\Downloads\$today.txt"
    New-Item -Path $filePath -ItemType File

```

```
Install-Module PSReadLine -Scope CurrentUser -Force -AllowPrerelease
pwsh
Get-Module -ListAvailable PSReadLine | Select Name, Version | Sort-Object Version
```