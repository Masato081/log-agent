def read_log(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.readlines()

def analyze_log(lines):
    errors = []
    warnings = []
    info = []

    for line in lines:
        line = line.strip()
        if "[ERROR]" in line:
            errors.append(line)
        elif "[WARNING]" in line:
            warnings.append(line)
        elif "[INFO]" in line:
            info.append(line)

    return errors, warnings, info

def generate_report(errors, warnings, info, ai_analysis):
    report = []
    report.append("# テスト結果レポート\n")
    report.append("## 概要")
    report.append(f"- ERROR件数：{len(errors)}")
    report.append(f"- WARNING件数：{len(warnings)}")
    report.append(f"- INFO件数：{len(info)}\n")

    report.append("## ERRORの詳細")
    for e in errors:
        report.append(f"- {e}")

    report.append("\n## WARNINGの詳細")
    for w in warnings:
        report.append(f"- {w}")

    report.append("\n## AI分析コメント")
    report.append(ai_analysis)

    return "\n".join(report)

# AI分析結果（Claude.aiからコピーした内容）
ai_analysis = """
🔴 ERROR
Test case 002: Null pointer exception
- 原因: 初期化されていないオブジェクト参照へのアクセス、またはAPIがnullを返した際の未処理
- 対処: 該当箇所にnullチェックを追加。セットアップで必要なオブジェクトが正しく初期化されているか確認

Test case 005: Audio output not detected
- 原因: テスト環境にオーディオデバイスが存在しない、または音声出力の権限・ドライバが未設定
- 対処: CI/CD環境では仮想オーディオデバイスを導入するか、音声出力部分をモック化してテストから切り離す

🟡 WARNING
Response time exceeded 3000ms
- 原因: DBクエリの遅延、外部API呼び出しのタイムアウト、またはテスト環境のリソース不足
- 対処: ボトルネックをプロファイラで特定し、クエリ最適化やキャッシュを検討
"""

# メイン処理
lines = read_log("test.log")
errors, warnings, info = analyze_log(lines)
report = generate_report(errors, warnings, info, ai_analysis)

# レポートをファイルに保存
with open("report.md", "w", encoding="utf-8") as f:
    f.write(report)

print("レポートを生成しました：report.md")
print(report)
