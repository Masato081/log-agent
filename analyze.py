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

ai_analysis = """
ERROR: Memory leak detected
- 原因: メモリが解放されていない
- 対処: Valgrindで特定しメモリ解放処理を追加

ERROR: Connection timeout
- 原因: サーバーダウンまたはネットワーク障害
- 対処: 疎通確認とリトライ処理の実装

WARNING: CPU usage exceeded 80%
- 原因: 無限ループや重い処理による負荷
- 対処: プロファイラでボトルネックを特定
"""

lines = read_log("test.log")
errors, warnings, info = analyze_log(lines)
report = generate_report(errors, warnings, info, ai_analysis)

with open("report.md", "w", encoding="utf-8") as f:
    f.write(report)

print("レポートを生成しました：report.md")
print(report)