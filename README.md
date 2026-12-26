# MTGライフカウンター

スマホを机に置いて使う、マジック:ザ・ギャザリング用のライフカウンターです。1〜4人の対戦に対応しています。
非公式の個人制作アプリです。

現在のバージョン:Ver.2.4

## できること

- ライフの増減:＋と−、±5、回し続けられるダイヤル(目盛りを押すとそこへ移動、重さは3段階)
- カウンター:毒・エネルギー・経験・RAD・チケット・統率者税・統率者ダメージなど。なぞって並べ替え
- エリアの回転:押すと時計回り、なぞると自由に回して上下左右に吸い付く
- 時間:経過時間、一時停止、試合終了、1/100秒の表示
- ダイス:4〜100面、コイン、先攻決め。6個まで同時
- 見た目:パーツごとの配色、数字の書体8種類、アニメーションのオン・オフ、縦横の切り替え
- 続きから再開(記録は端末の中だけに保存)

## 使い方

- 開く:https://35quiet.github.io/mtg-life-counter/
- iPhone:Safariの共有ボタン →「ホーム画面に追加」
- Android:Chromeのメニュー →「ホーム画面に追加」

## 構成

| 場所 | 中身 |
|---|---|
| `index.html` `manifest.webmanifest` `sw.js` `icon-*.png` | 配信する一式 |
| `src/app.html` | 本体(画面・動き・処理)。直すのはここ |
| `src/fonts.css` `src/icons.json` | 埋め込む書体とアイコン |
| `src/make_fonts.py` | 書体を作ったときの記録用スクリプト |
| `build.py` | `src/` から配信用の一式を作る |
| `tests/smoke.py` | 画面を動かして確かめるテスト(Playwright) |
| `assets/` | アイコンの元データと、書体・アイコンのライセンス |

## 直し方

1. `src/app.html` を直し、`VER` と `NEWS` を更新する
2. `python3 build.py` を実行する

## 素材

- アイコン:[game-icons.net](https://game-icons.net)(Lorc、Delapouite ほか、CC BY 3.0)。`assets/icons/CREDITS.txt`
- 数字の書体:`assets/FONT-LICENSES.txt`
