了解しました 👍
では、**Qiita にそのまま投稿できる体裁**で、
今回あなたがハマったポイント・設定・できること／できないことを **事実ベース＋設計意図込み**でまとめます。

以下は **コピペ可** です。

---

# Python + PowerShell + AIShell で AI エージェントにファイル操作をさせるまでの整理（できること／できないこと）

Microsoft の **AI Shell（AIShell）** を使うと、
PowerShell 上で AI エージェントがコマンドを提案・実行できます。

しかし、**Python から CLI 経由で自律的にファイル操作させようとすると、かなり罠が多い**です。
本記事では、実際に検証して分かった

* 必要な前提条件・設定
* できること／できないこと
* なぜそういう挙動になるのか（設計理由）
* 実運用での現実解

をまとめます。

---

## 結論（先に）

* **AIShell は実際に PowerShell コマンドを実行できる**
* ただし **`run_command_in_terminal` には必ず人間の承認（Continue?）が入る**
* **この承認を設定で無効化する方法は現時点では存在しない**
* CLI から完全自律実行したいなら
  👉 **「AIは生成のみ、実行は Python 側」** に分離するのが正解

---

## 1. 動作確認した環境

* Windows 11
* PowerShell 7.x（`pwsh`）
* AI Shell `1.0.0-preview.8`
* Agent: `openai-gpt`
* Active GPT: `ps-gpt4o`
* Python 3.11

※ **Windows PowerShell 5.1 は非推奨**（後述）

---

## 2. 必須前提条件（ここが一番重要）

### 2.1 PowerShell 7.x を使う

AIShell は **PSReadLine 2.4.3 以上**を要求します。

```powershell
Get-Module -ListAvailable PSReadLine | Select Version
```

例：

```
2.0.0
2.3.6
2.4.5   ← OK
```

PowerShell 5.1 では満たせないケースが多いため、**`pwsh`（PowerShell 7）必須**。

---

### 2.2 PSReadLine を明示的に Import できること

```powershell
Import-Module PSReadLine -MinimumVersion 2.4.3
```

これが通らない場合、AIShell はロードできません。

---

## 3. AIShell の構成要素を正しく理解する

AIShell には **3つの顔**があります。

| 名前               | 役割                       |
| ---------------- | ------------------------ |
| `aish`           | スタンドアロンCLI（単発クエリ用）       |
| `Start-AIShell`  | PowerShell にサイドカーUIを起動   |
| `Invoke-AIShell` | **起動済み AIShell にクエリを送る** |

### 重要ポイント

* `Invoke-AIShell` **単体では使えない**
* **必ず `Start-AIShell` によって channel（named pipe）が作られている必要がある**
* channel が無いと `Channel has not been setup yet.` エラーになる

---

## 4. AI が「実際にファイルを作る」ことは可能か？

### 結論：**可能**

対話モードでは、以下のように **AI が PowerShell コマンドを実行する**。

```
╭─ Tool Call Request ─╮
│ Run run_command_in_terminal │
│ command: New-Item ... │
╰───────────────────────╯
```

結果として：

```
The file xxxx.txt has been successfully created
```

👉 **AIShell は単なるコード生成ではなく、実行能力を持つ**

---

## 5. ただし必ず「Continue?」が出る

`run_command_in_terminal` を使うと、必ず以下が挟まる。

```
Tool Call Request
Continue?
```

### これは何か？

* PowerShell の `Read-Host` ではない
* stdin も見ていない
* **AIShell UI（TUI）レイヤーでの安全確認**

つまり：

* Python から `\n`（Enter）を送っても無効
* `-y` や `--force` のようなオプションは存在しない
* 設定ファイルでも無効化不可（現時点）

👉 **仕様であり、安全装置**

---

## 6. 「Enter キーを送ればいいのでは？」について

### 技術的には可能な方法

* pyautogui
* SendKeys
* UI Automation

### しかし結論

* フォーカス依存
* CI / RDP / サーバーで破綻
* セキュリティ的にもアウト

👉 **実験用途以外では非推奨**

---

## 7. Python から操作する場合の落とし穴

### 7.1 subprocess は毎回「別 PowerShell」

```python
subprocess.run(["pwsh", "-Command", "..."])
```

これは：

* 新しい PowerShell プロセス
* 既存の Start-AIShell セッションとは無関係

👉 **Import-Module は毎回必要**

---

### 7.2 文字化け問題（Windows）

PowerShell の既定コードページは cp932。

#### 対策（必須）

```powershell
$OutputEncoding = [Text.UTF8Encoding]::new()
[Console]::OutputEncoding = [Text.UTF8Encoding]::new()
```

Python 側：

```python
encoding="utf-8"
errors="replace"
```

---

## 8. 実運用での現実解（おすすめ）

### ❌ やらない方がいいこと

* AIShell に完全自律実行させる
* Continue? を無理やりスキップ

### ✅ おすすめ構成

```
Python
 ├─ Invoke-AIShell（生成専用）
 │    └─ 実行可能な PowerShell を1つだけ生成
 └─ 実行エンジン（pwsh）
      ├─ コマンド検証（ホワイトリスト）
      └─ 自動実行
```

#### メリット

* Continue? が出ない
* CI で動く
* 安全制御できる
* Microsoft の設計思想とも一致

---

## 9. まとめ

| 項目             | 結論           |
| -------------- | ------------ |
| AIShellは実行できる？ | ✅ できる        |
| CLIから完全自律実行？   | ❌ 不可         |
| Continue?を消せる？ | ❌ 不可         |
| Enterキー送信で回避？  | ❌ 効かない       |
| 正解の設計          | **生成と実行を分離** |

---

## おわりに

AIShell は
**「人間が PowerShell を安全に使うための AI」**
として非常によく設計されています。

一方で、

> CLI から完全自律エージェントを作りたい

という用途では、**Python 側での制御が必須**です。

用途を見誤らなければ、AIShell は強力な相棒になります。

---

以上です。
同じところでハマる人の助けになれば幸いです。
