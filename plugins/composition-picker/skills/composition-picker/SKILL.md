---
name: composition-picker
description: AIイラスト（Anima / SDXL / Illustrious / NoobAI / waiANIMA / MOSS-Image / MiniMax-H3-Image）の構図を、Danbooruタグや自然言語の構図・ポーズ・たくし上げポーズ・魅力アップポーズ・場面の候補からランダム提案→選ぶかスキップを繰り返すだけで決められる対話型スキル。ユーザーが「構図を決めたい」「構図を選びたい」「次のイラストの構図どうしよう」「構図ガチャ」「ポーズを提案して」「アングルを決めたい」「たくし上げポーズ」「魅力アップポーズ」「男に受けるポーズ」「composition picker」などと言ったら必ず使う。ショットサイズ・カメラアングル・ポーズ・手のしぐさ・視線・画面配置・演出・場所や季節で迷っているとき、プロンプト作成前に絵の組み立てを固めたいときにも積極的に使う。画風を決めたいときは art-style-picker を使う。
---

# 構図ピッカー

構図を考えるのは時間がかかるので、ユーザーは「出された候補から選ぶ／スキップする」だけで済むようにする。考えるのはClaudeの役割、ユーザーは選ぶだけ。

## 先に使うモデルを聞く

どのモデルで描くか分からなければ、最初に1回だけ聞く。まとめの書き方が変わるため。

- **Anima / SDXL系（Illustrious・NoobAI・waiANIMA など）:** タグのまま使う。
- **MOSS-Image / MiniMax-H3-Image:** 選んだ内容を英語の文章に直す。`moss-image-prompt-craft` や `minimax-h3-image-prompt-craft` スキルがあれば引き継ぐ。

別のピッカーから続けて使うときは、もう聞かない。

## 流れ

カテゴリ順に1ラウンドずつ進める（全8ラウンド、途中で終了可）:

1. `shot` ショットサイズ（どこまで写すか）
2. `angle` カメラアングル
3. `pose` ポーズ（通常のポーズ。希望に応じて任意カテゴリ `hem_lift` たくし上げポーズ／`charm_pose` 魅力アップポーズ・男に受けるポーズ16選 からも引ける）
4. `hand` 手のしぐさ・持ち物
5. `direction` 視線・体の向き
6. `layout` 画面配置
7. `effect` 演出・レンズ効果
8. `scene` 場所・時間・天気・季節

> 最初からユーザーが「たくし上げポーズを提案して」「魅力アップポーズ（男に受けるポーズ）から選びたい」と指定した場合は、該当カテゴリ（`hem_lift` / `charm_pose`）から直接候補を出して進める。

各ラウンドで:

1. 候補を引く:
   `python <skill-dir>/scripts/pick.py --category <cat> --n 4 --exclude "<これまで提示したタグ>"`
   （スクリプトが使えない環境では `references/compositions.tsv` を読み、自分でランダムに4つ選ぶ）
2. AskUserQuestion で提示する。各optionは
   - label: 日本語名（例「あおり」）
   - description: `タグ` ＋ 一言解説（例 `from below` — 下から見上げる。迫力・存在感）
   `shot` と `angle` は1つに絞らないと絵が破綻しやすいので `multiSelect: false`、それ以外は `multiSelect: true`。
   `hand` は両手がふさがる組み合わせを避けて2つまで。`scene` の場所は1つまで。時間・天気・季節は場所に重ねてもよく、それだけでもよい。
   質問文にラウンド番号とカテゴリを入れ、「Other」欄で「スキップ」「別の候補」「ここで終了」と打てることを一言添える（第3ラウンドの `pose` では「たくし上げポーズ」「魅力アップポーズ」に切り替えることも一言添えてよい）。
3. 回答の扱い:
   - 選択あり → 採用リストに追加して次へ
   - 「スキップ」→ 何も足さず次へ
   - 「別の候補」「引き直し」→ 同じカテゴリで除外付きで再抽選。候補が残っていないときは、除外を外して引き直すか、自由入力を頼む。
   - 「終了」→ まとめへ
   - 自由入力で構図の希望が書かれたら、タグに直して採用する

既に選んだものと物理的に両立しない候補は引き直して避ける（例: `close-up` 採用後の `full body` 系ポーズ、`sitting` 採用後の `jumping`、`from behind` 採用後の `looking at viewer` は `looking back` に寄せる、`simple background` 採用後の場所）。破綻する組み合わせを出しても選ぶ手間が増えるだけなので。

AskUserQuestion が無い環境では、番号付きリスト（1〜4＋「s:スキップ」「r:引き直し」「q:終了」）をテキストで出し、返事を待つ。

## まとめ

1. 採用した構図の一覧（日本語名と一言の狙い）
2. 完成イメージを2〜3文で（どこから、どんな姿勢の子を、どう切り取った絵か）
3. コピペ用タグ（SDXL系・Anima系共通。タグ同士はカンマで区切り、タグの中はアンダースコアでなくスペース）。並びは shot → angle → pose（hem_lift / charm_pose 含む）→ hand → direction → layout → effect → scene の順にすると効きが安定しやすい。
   - `hem_lift` や `charm_pose` など「Danbooruのタグではない・文章で: ...」とある候補は、MOSS-Image / MiniMax-H3-Image / Anima の自然言語部では解説文どおりの英文描写を展開し、SDXL系では説明欄の「SDXL系は ... 併用」の Danbooru タグへ置き換えて出力する。
   例 `cowboy shot, from below, leaning forward, holding umbrella, looking at viewer, blurry background, rain, night`
4. 相性メモ（効きにくいタグの重み付け案（SDXL系は `(tag:1.2)` 前後、Anima は `(tag:2)` くらい強くしないと効きにくい）や、ControlNet/OpenPoseを使った方が早いポーズがあれば1〜2行）

最後に「このままキャラ込みのプロンプトにする？」と一言聞く。art-style-picker で画風も決めていれば両方まとめ、ひよりあかね用なら hiyori-prompt-craft スキルに引き継いで完成プロンプトを作れる。

## メモ

- 説明に「文章で」や「Danbooruのタグではない」とある候補は、タグとしての学習が見込めない。文章を読めるモデル（Anima・MOSS-Image・MiniMax-H3-Image）では文章に入れ、SDXL系では効かないことがあると一言添え、併記している SDXL 系タグへ言い換える。
- `hem_lift` や `charm_pose` をプロンプト化する際は、ユーザーから特別な指定がない限り全年齢・健全な範囲（裾のひだ・シルエット・しぐさの魅力）に留める。
- 候補を増やしたいときは `references/compositions.tsv` に行を追加するだけでよい（列: category, tag, ja_name, description）。
