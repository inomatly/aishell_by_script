import subprocess

prompt = r"C:\Users\tamag\Downloadに今日の日付が名前になったyyyymmdd.txtを作成してください。テキストファイルの中には、カレーのレシピを500字くらいで書いてください。"

cp = subprocess.run(
    ["aish", prompt],
    capture_output=True,
    text=True,
    encoding="utf-8",     # ★ここ
    errors="replace"      # ★まずは安全に（壊れた文字は置換）
)

print(cp.stdout)
print(cp.stderr)
