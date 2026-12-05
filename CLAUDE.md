# 10こいり おかしばこ（幼児向け算数＋時計アプリ）

就学前の子ども用に作る、1ファイル完結のHTML学習アプリ。ひらがな中心・やさしい口調。
- 本体: `index.html`（約210KB、CSS/JS込み・外部依存なし）
- 公開先（Claudeのアーティファクト）: slug `e04a28e9-703e-4a10-baa5-2fa5751f9e9d`（旧版・引っ越し元。今後の正本は GitHub の yume-labo/okasibako）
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
- ホーム（2026/12/04 整頓）: けいさんで あそぶ＝1 10をつくろう(`s1m`) / 2 いくつといくつ(`ik`) / 3 さくらんぼ(`s2`。旧4はやわざ・5けいそくを統合、s3/s4 は s2 へ)。もっと あそぶ＝やさしい けいさん(`emenu`) / 3つの かず(`t3menu`) / とけい(`ckmenu`)。ほかにストップウォッチ・タイマー。
- **メニューの標準様式**：`modeGrid(cols,cell,extra)` で「① えで かんがえる ② しきだけ ③ はやわざ えつき ④ はやわざ」の4段（`M4`、キーは pic/num/fpic/fnum）×列（たしざん/ひきざん/まぜまぜ 等、`OPS3`）。新シリーズもこれにそろえる。さくらんぼは ⑤⑥けいそく 10/20もん を追加段に。3つのかずは ①②＝じゅんばんに、③④＝いっきに（えつきは `eScene`/`t3Vis`）。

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

## 引き継ぎ（2026/12/1）— 次にやること
- 正本は GitHub `yume-labo/okasibako`（public、Pages設定はユーザーがブラウザで実施）。今後はここを直して push。アーティファクトとの二重管理はしない。
- ゆめラボのトップへの掲載は**まだしない**（ユーザー判断。品質確認が先）。
- 記録は端末のlocalStorageのみ（公開サイトに window.claude は無い）。個人名・学校名・書き出しコードをリポジトリに入れない（`backups/` は .gitignore）。
1. **読み上げの総点検**：`tests/test8.py` が出す `said.txt` を、全ステップ（10をつくろう／いくつといくつ／さくらんぼ／はやわざ／やさしい計算／3つの数）にも広げて、読み間違い・漢字/数字の読み残しを洗い出す。`yomi()` に追加して直す。
2. **別の声（ずんだもん等）を選べるように**：他の利用者が使う前提。方式は要相談。候補：(a) 固定文を事前に音声ファイル化して同梱（数字が入る文は部品化が必要）、(b) 外部の音声合成API（通信が出る・学校のWebフィルタで止まる恐れ・利用規約とクレジット表記「VOICEVOX:ずんだもん」を要確認）。標準は今の SpeechSynthesis のまま、設定の「おうちの ひと」で声を切りかえる形が安全。

## ゆめラボの算数リポジトリの分け方（2026/12/1 決定）
- 学習指導要領の領域どおりに分ける：`kazu`（数と計算）／`katachi`（図形）／`hakaru`（測定：時計・長さ・かさ・重さ）／`kawari`（変化と関係）／`shiraberu`（データの活用）。
- このアプリは `okasibako` → `kazu` に改名予定。時計は当面ここに同居（あとで `hakaru` に分けても、同じ origin なので localStorage の記録＝おかしは共有できる）。
- ゆめラボのサイトに載せる表示名は、リポジトリ名とは別に、もっとかみ砕いた子ども向けの言葉にする方針。

## おかしの こうぼう（2026/12/02 実装）— 仕様は `docs/kobo.md`
- 図鑑15種コンプリート → ホーム表示時に `koboIntro()`（フェード＋背景 `body.kobo`、好きなおかし2つ選び、プレゼント6つから2つ）。
- セーブは `S.kobo`（opened/targets/made/inv/tools/seen/tt）。入手は結果画面で `runReward()` → `koboAfterSeries()`、けいそく（kresult）は `KB` でブロンズ/シルバー/ゴールド（1問あたり 5/3.5/2.5秒、1回で正解80%以上）。
- 画面 `kobo`（つくる/レシピ/ざいりょう/どうぐ）。イラスト `itemSVG()` は仮（手順5で磨く）。テストは `node tests/test_kobo.js`。
- 未対応：けいそくメニューにブロンズ等の基準表示、読み上げの追加確認、とけい等はけいそく以外のはやわざボーナス。
- かせきクッキー（2026/12/02）：シリーズ2回ごとに「？？？のかせきクッキー」が1まい（`fossilDrop`、同じピースは出ない）。ピースが全部（3〜4）そろうと、こうぼうの「かせき」タブが「パズル！」になる。はめると恐竜が色づいて完成（`fossilBind`）、次の恐竜が自動で？？？に。`DINOS`（今は ティラノ・ステゴ。SVG `dTrexArt/dStegoArt` は仮。ユーザーの画像に差しかえ可）。`S.kobo.fossil={done,got,ctr}`。テスト `node tests/test_fossil.js`。
- いくつといくつの支援（2026/12/02）：①こたえの かず しぼりこみ（`S.settings.ikmax`＝1/2/3/0=ぜんぶ、メニューの `#ikSeg`）②（2026/12/05 改訂。「？」のふたは子どもが混乱したので廃止）わくは最初から n こ分の大きさで a こだけ入っている。→／「ふやす」で青いおかしが1こずつ増える。数は**つづきから数える**（ピンクの最後に a、青に a+1, a+2…を表示・読み上げ。指で数えるのと同じ）。いっぱい（n）になると、増えた分の下に 1,2,3… を順に出して「ふえたのは いち、に…」と数える。、←／「へらす」で減る。n こで止まる（`ikVis/ikStep`、flash の `p.arrow/onShow/usedAid`。使ったら はやわざ★ なし）③問題文の読み上げ（`p.voice` を `flash()` が `say`）。テスト `node tests/test_ik_aid.js`。
- 自動セーブ（2026/12/02）：アーティファクト KRFq は `capabilities: {db:{}, user:{}}` で公開。起動時に `connectRemote()` が `data/users/<id>/save` を読み、ローカルより新しければ反映、こちらが新しければ送る。**KRFq の URL を更新し続ければ、版を上げても記録は消えない**（db はアーティファクトごとに1つ。削除するまで残る）。`url` を付けずに公開すると別アーティファクトになるので注意。
- はやわざを全シリーズに（2026/12/03）：10をつくろうはメニュー `s1m`（えで／はやわざ えつき／はやわざ、`HY`）、いくつといくつはメニューに はやわざ2段（`hy`）、3つのかずは ③はやわざ（`mode:'fast'`、基準秒は `goalX:2`）、とけいはホームの `#ckSeg`（`S.settings.ckfast`、1問 goal×3秒以内・1回で正解で★、レッスン省略）。はんこは `pushStamp(op)`、op＝ten/ik/t3/ck（色 `ST_COL`）。テスト `node tests/test_hayawaza.js`。
- まえ・つぎの シリーズボタン（2026/12/05）：`SERIES`（s1m→ik→s2→emenu→t3menu→ckmenu の順）。`go()` のあとに `addSeriesNav(name,arg)` が、メニューでは見出しの下に「◀まえ／つぎ▶」、結果画面では下に「◀まえ／○○の メニュー／つぎ▶」を足す（`.snav`）。
- もどるボタン（2026/12/05）：ヘッダーの `#backBtn`（ホームでは隠す）。`parentOf(name,arg)` で1つ上へ：あそぶ画面→そのシリーズのメニュー、メニュー／図鑑／こうぼう→ホーム、結果→メニュー。3つのかずは くりあがり の選択を保ったまま戻る。
- デスクトップアプリ化（2026/12/05）：KRFq を `capabilities: {db:{}, user:{}, desktop:{}}` で公開。Claude デスクトップアプリでは、ヘッダーの「アプリに する／アプリで ひらく」（`offerApp()`、`desktop.install`）か、アーティファクトのメニューの「Install as app」で、専用ウィンドウ＋アイコンのアプリになる。ブラウザでは `state()` が unavailable なのでボタンは出ない。同じアーティファクトなので記録（db）は共通。**次に公開するときも capabilities は省略（引き継がれる）か、3つとも書く**。
- アカウント保存の安全化（2026/12/05）：`connectRemote()` は「おかしの数（shop.total）が多いほう」を採用（同じなら新しいほう）。空の新しい窓（デスクトップアプリ等）が記録を上書きしない。つながらなければ8秒ごとに最大5回＋窓のfocusで再接続。状態は「おうちの ひと」の保存欄に「いま：…」で表示（`REMOTE.status`）。**db の snap.data() は凍結オブジェクトなので必ず JSON で深いコピーしてから applyData**（しないと TypeError: read only）。テスト `node tests/test_remote.js`（window.claude を模擬）。ArtifactData で `data/users/me/save` を読めば、アカウント側の記録を確認できる。
