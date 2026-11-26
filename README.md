# Bunkyo Game Studio のゲーム一覧

Bunkyo Game Studio のゲーム（アプリ・ブラウザ版）が「ほかのゲーム」として読み込む一覧です。
ここを書きかえると、アプリを出し直さなくても、すでに配っているゲームの「ほかのゲーム」が変わります。

- `games.json` … ゲームの一覧（文字とリンク）
- `banners/` … バナー画像
- `scripts/check.py` … 一覧の書き方を確かめるスクリプト（`python3 scripts/check.py`）

ゲームが読むのは次のアドレスです。**リポジトリ名・ファイル名・ブランチ名（main）を変えると、配ったアプリが読めなくなります。**

```
https://raw.githubusercontent.com/bunkyo-game-studio/games/main/games.json
```

## 新しいゲームを足すとき

1. `banners/` にバナー画像を入れる（横 720 × 縦 378 の JPEG、200KB まで）
2. `games.json` の `games` に1件足す（下の例をコピーして書きかえる）
3. コミットする

反映されるまで：GitHub 側で最大5分。アプリは次に起動したときに読み込みます。

```json
{
  "id": "kyoei",
  "title": "巨影 KYOEI",
  "text": "巨大なものから、逃げろ。",
  "title_en": "KYOEI",
  "text_en": "Run from the giants.",
  "banner": "banners/kyoei.jpg",
  "ios": "https://apps.apple.com/app/id6820296391",
  "android": "https://play.google.com/store/apps/details?id=com.bunkyolab.kyoei",
  "web": "https://bunkyo-lab.com/gamestudio/kyoei/"
}
```

| 項目 | 内容 |
|---|---|
| `id` | ゲームの名前（半角小文字・数字・ハイフン）。スタジオのフォルダ名と同じにする。ゲームは自分と同じ id を一覧から外して表示する |
| `title` / `text` | 日本語の名前と、ひとこと（20字くらいまで。結果画面では1行に切られる） |
| `title_en` / `text_en` | 英語の名前と、ひとこと（英語モードで使う。なければ日本語） |
| `banner` | バナー画像（`banners/〜.jpg`） |
| `ios` | App Store のリンク（iPhone のアプリはこれを開く） |
| `android` | Google Play のリンク（Android のアプリはこれを開く） |
| `web` | ブラウザで遊べるページ。アプリがないゲームは、アプリからもこれを開く |
| `new` | `true` にすると「NEW」がつく（なくてよい） |
| `hide` | `true` にすると一時的に出さない（なくてよい） |

- 並びは `games.json` に書いた順。結果画面では1つずつ順番に出る
- そのスマホのストアのリンクも `web` もないゲームは、そのスマホでは出ない（iPhone に Google Play のリンクは出さない）
- バナーには、ストアのバッジや「Android」「iPhone」などの文字を入れない（App Store の審査のため）
- リンクは `https://` だけ。書き方を間違えて読めないときは、アプリは前に読めた一覧をそのまま使う
- ここに置くのは画像・文字・リンクだけ。プログラム（.js など）は置かない（アプリが外からプログラムを読み込むのは App Store の規約で禁止）
