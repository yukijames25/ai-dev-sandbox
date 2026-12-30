# ai-dev-sandbox

## 目的
`ai-dev-hub`のワークフローを試すためのリポジトリ。時間を扱う小さなPython関数を題材にする。

## 技術と構成
- Python 3、標準ライブラリのみ
- `duration.py`: 関数
- `tests/`: unittest

## コマンド
- テスト: `python3 -m unittest discover -s tests -t .`

## 規約
- 1つのIssueにつき1つのPRにする。
- 依存ライブラリや不要なファイルを増やさない。
- 不正な入力には`ValueError`を出す。
