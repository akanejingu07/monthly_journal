# 月記帳（Monthly Journal）

月ごとに記録を残すための、シンプルな Web 日記アプリです。  
目標と自由記述を中心に、「あとから静かに振り返る」ことを目的としています。

Flask と SQLite を用いた、個人利用を想定した軽量な構成です。

---

## 特徴

- 月単位での記録管理
- 目標と自由記述を保存
- 一覧表示・編集機能あり
- カード風のシンプルなUI
- スマートフォン対応
- SQLite を使用（無料・ローカル保存）

---

## 技術構成

- Python 3
- Flask
- SQLite
- HTML / CSS

---

- `app/`  
  Flask アプリ本体
- `templates/`  
  HTML テンプレート
- `static/`  
  CSS などの静的ファイル
- `instance/`  
  SQLite データベース保存先

---

## セットアップ方法

1. リポジトリを取得
```bash
git clone <repository-url>
cd monthly_journal

2. 仮想環境を作成（任意）
python -m venv venv
source venv/bin/activate

3. 依存関係をインストール
pip install -r requirements.txt

4. アプリ起動
python run.py
ブラウザで以下にアクセスしてください。
http://127.0.0.1:5000

---

## データ保存について

SQLite を使用しています
データは instance/ フォルダ内に保存されます
SQLite 自体は完全に無料で、利用期限はありません
※ 無料クラウド環境では再デプロイ時にデータが消える可能性があります
※ 個人利用の場合は、定期的なバックアップを推奨します

---

## 想定用途
個人の日記・月報
気持ちや思考の整理
目標の振り返り
静かな自己記録ツール

---

## ライセンス
このプロジェクトは個人利用を想定しています。
必要に応じて自由に改変してください。