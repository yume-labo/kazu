# 10こいり おかしばこ（幼児向け算数＋時計アプリ）

就学前の子ども用に作る、1ファイル完結のHTML学習アプリ。ひらがな中心・やさしい口調。
- 本体: `index.html`（約210KB、CSS/JS込み・外部依存なし）
- 公開先（Claudeのアーティファクト）: slug `e04a28e9-703e-4a10-baa5-2fa5751f9e9d`
  https://claude.ai/artifact/UhPB6DvKjRbiw5JJ5z3HdN （最新公開版 1796093714-90dd = この index.html）
- 別チャット「幼児向け計算アプリ」でも同じアーティファクトを編集することがある。**作業前に必ず公開版を読み直して index.html と cmp**し、差があれば公開版を土台にする。

## 作業ルール
- 返信は日本語。端的に、小見出し＋要点は最大3つ。最後に「今すべきこと」を1つだけ。
- 返信のたびに bash で JST 時刻を取る。確認した方が精度が上がるなら、回答前に質問する。
- 変更は `rep(old,new)`（一致がちょうど1件であることを検証するPython置換）でパッチ → `<script>` を抜き出して `node --check` → テスト → 公開。
- 公開は `mcp__claude-artifacts__publish_files`（as=index.html, base_version=最新版）。

## 構成（IIFE、vanilla JS）
- ルーター `go(name,arg)` と `SCREENS`。ホーム→各ステップ/とけい/ストップウォッチ・タイマー。
- 問題エンジン `flash()`（数字パッド。`p.prompt/visual/eqHTML/explain/fact/aid`）。ごほうびは `record/addSweet/runReward`（おかしばこ）。
- セーブ `S`（localStorage `okashibako-10-v1`＋リモートdb同期）。`S.clock`＝時計の記録、`S.settings.erange`＝やさしい計算の範囲。
- 効果音 `sfx()`、読み上げ `say()`（SpeechSynthesis）。**読み上げ前に `yomi()` が文を全部ひらがなに変換**（`ymMin/ymHour/ymDur`。10分=じっぷん、何時何分=なんじなんぷん、1はこめ=ひとはこめ など）。新しい文言を足したら読みを確認する。
- 時計: `mountClock`（SVG時計・ドラッグ/クリック選択＋矢印キー）、`ckplay`、ステージ `genC1..genC7`、レッスン `CL1..CL7`、`CSTAGES`。短針=ピンク(じ)、長針=青(ふん)。
- ホームのステップ: 1 10をつくろう / 2 いくつといくつ（絵あり・えなし）/ 3 さくらんぼ / 4 はやわざ（はこ・さくらんぼ版）/ 5 けいそく。ほかに「やさしい けいさん」（繰り上がり下がりなし、10まで/20まで/ぜんぶ）、「3つの かず」、「とけい」7ステージ、ストップウォッチ・タイマー（ホームのみ。5〜30分、時間が来たら画面通知）。

## テスト（Playwright、システムChrome `/usr/bin/google-chrome`）
- `python3 tests/test8.py` … 時計全ステージ自動プレイ＋読み上げ文を `said.txt` に出力（漢字・数字の読み残しを確認）
- `python3 tests/regress.py` … 10をつくろう/はやわざ/キー操作の回帰
- test.py〜test7b.py … 機能別（時計、やさしい計算、3つの数、いくつといくつ、えなし 等）
- フォントはroute abort、`pg.clock.install()`/`run_for` で時間を早送り。

## 履歴・参考
- `archive/` … app2〜7（過去版）、orig.html（時計追加前）、patch2〜5.py（旧パッチ）。通常は触らない。
- `src_clock/` … 最初の時計モジュールの元ソース（今は index.html に統合済み）。

## 時計の見た目（2026/12/1）
- 時計SVGの viewBox は -130..130（テストの座標計算も 260/130）。
- とけい1つだけの画面は `.ck-card.solo`：左に大きな時計、右に問題文・凡例・こたえ。
- ステージ4「なんじ なんぷん」は `fine:true` で1分目盛りを濃く太く（`.fine .tk1`）。画面の明るさを落としているため。
- 見た目の確認は `python3 tests/shotlay.py <名前>`（1280×800 と 1024×768 で全ステージ撮影）。
- こたえ欄は `.ans-g`（□＋単位のまとまり。「あと」も同じまとまりに入れる）。solo では縦に並べて位置を固定。
- 記録のひきつぎ：おうちの方へ →「書き出す」で `OKASHIBAKO1:`＋base64(JSON) の文字列、「読みこむ」で置きかえ（`bindXfer`）。テストは `tests/test_xfer.py`。
- 公開サイト（GitHub Pages, yume-labo）では window.claude が無いので localStorage のみ＝端末・ブラウザごとに別々の記録。
