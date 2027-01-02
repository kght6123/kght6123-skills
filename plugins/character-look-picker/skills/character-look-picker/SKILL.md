---
name: character-look-picker
description: AIイラスト（Anima / SDXL / Illustrious / NoobAI / waiANIMA / MOSS-Image / MiniMax-H3-Image）で描く女性キャラの外見（髪色・髪型・目・表情・体型・肌・アクセント）を、Danbooruタグからランダム提案→選ぶかスキップを繰り返すだけで決められる対話型スキル。ユーザーが「キャラの見た目を決めたい」「好みの女の子の特徴を選びたい」「外見ガチャ」「表情を決めたい」「表情ガチャ」「髪型や体型を提案して」「キャラデザを決めたい」「character picker」などと言ったら必ず使う。新キャラや今回の女性キャラの容姿・表情で迷っているときにも積極的に使う。画風は art-style-picker、構図は composition-picker の担当。
---

# キャラ外見ピッカー

キャラの見た目を考えるのは時間がかかるので、ユーザーは「出された候補から選ぶ／スキップする」だけで済むようにする。

## 先に使うモデルを聞く

どのモデルで描くか分からなければ、最初に1回だけ聞く。まとめの書き方が変わるため。

- **Anima / SDXL系（Illustrious・NoobAI・waiANIMA など）:** タグのまま使う。
- **MOSS-Image / MiniMax-H3-Image:** 選んだ内容を英語の文章に直す。`moss-image-prompt-craft` や `minimax-h3-image-prompt-craft` スキルがあれば引き継ぐ。

別のピッカーから続けて使うときは、もう聞かない。

## 流れ

カテゴリ順に1ラウンドずつ（全8ラウンド、途中で終了可）:

1. `age` 年齢感
2. `hair` 髪色
3. `hairstyle` 髪型・前髪
4. `eyes` 目
5. `face` 表情・顔のポイント
6. `body` 体型
7. `skin` 肌
8. `accent` アクセント

各ラウンドで:

1. 候補を引く:
   `python <skill-dir>/scripts/pick.py --category <cat> --n 4 --exclude "<これまで提示したタグ>"`
   （使えない環境では `references/looks.tsv` から自分でランダムに4つ選ぶ）
2. AskUserQuestion で提示。label は日本語名、description は `タグ` ＋一言解説。
   `age` と `hair` は1つに絞るので `multiSelect: false`、他は `multiSelect: true`。
   `age` の候補は3つだけなので、いつも3つとも出す。このラウンドだけは「別の候補」「r:引き直し」を案内せず、引き直しと言われたら、ほかの年齢感を自由入力で頼む。
   `skin` は「色1つ＋質感1つ」まで（質感は `shiny skin` と `body freckles`）。
   髪の長さ・目の色・胸の大きさも1つずつ（`heterochromia` と `multicolored eyes` のときは目の色を2つ選べる）。2つ以上選ばれたら、どれにするか聞く。
   `hairstyle` は「長さ（ロング・ミディアム・ボブ・ショート）＋アレンジ（結び方・カット）＋前髪・顔周り＋質感（ストレート・ウェーブ等）」の4要素を組み合わせると狙い通りに決まりやすい。
   「Other」欄で「スキップ」「別の候補」「ここで終了」と打てることを一言添える。
3. 回答の扱い：選択→採用して次へ／スキップ→次へ／引き直し→除外付き再抽選／終了→まとめへ／自由入力→タグに直して採用。候補が残っていないときは、除外を外して引き直すか、自由入力を頼む。

矛盾する候補は引き直して避ける（例: `short hair` 採用後の `twintails`、`plump` 採用後の `abs`、`smile` と `expressionless`）。

AskUserQuestion が無い環境では、番号付きリスト（1〜4＋「s:スキップ」「r:引き直し」「q:終了」）をテキストで出し、返事を待つ。

## まとめ

1. 採用した特徴の一覧（日本語名と一言）
2. どんな女性かを2〜3文で（第一印象・雰囲気）
3. コピペ用タグ。順番は `1girl, 年齢感, 髪色, 髪型, 目, 顔, 体型, 肌, アクセント`
   例 `1girl, mature female, grey hair, long hair, swept bangs, yellow eyes, tareme, light smile, mole under eye, narrow waist, long legs, pale skin, earrings`
4. 相性メモ（効きにくいタグの重み付け案などがあれば1〜2行。SDXL系は `(tag:1.2)` 前後、Anima は `(tag:2)` くらい強くしないと効きにくい）

最後に「画風（art-style-picker）や構図（composition-picker）も決める？」と一言聞く。すでに決めていれば全部まとめた1本のプロンプトにして出す。

## メモ

- 説明に「文章で」や「Danbooruのタグではない」とある候補は、タグとしての学習が見込めない。文章を読めるモデル（Anima・MOSS-Image・MiniMax-H3-Image）では文章に入れ、SDXL系では効かないことがあると一言添える。
- 候補を増やしたいときは `references/looks.tsv` に行を追加（列: category, tag, ja_name, description）。
