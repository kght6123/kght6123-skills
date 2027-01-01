---
name: outfit-picker
description: AIイラスト（Anima / SDXL / Illustrious / NoobAI / waiANIMA / MOSS-Image / MiniMax-H3-Image）で描く女性キャラの服装を、Danbooruの衣装タグや自然言語の衣装候補からランダム提案→選ぶかスキップを繰り返すだけで決められる対話型スキル。ユーザーが「服装を決めたい」「衣装を選びたい」「コーデを考えて」「服装ガチャ」「衣装ガチャ」「今回の服どうしよう」「スカートの種類から選びたい」「スカートを提案して」「outfit picker」などと言ったら必ず使う。テーマ衣装・トップス・ボトムス（スカート各種含む）・靴・小物・色柄で迷っているときにも積極的に使う。外見は character-look-picker、画風は art-style-picker、構図は composition-picker の担当。
---

# 服装ピッカー

コーデを考えるのは時間がかかるので、ユーザーは「出された候補から選ぶ／スキップする」だけで済むようにする。

## 先に使うモデルを聞く

どのモデルで描くか分からなければ、最初に1回だけ聞く。まとめの書き方が変わるため。

- **Anima / SDXL系（Illustrious・NoobAI・waiANIMA など）:** タグのまま使う。
- **MOSS-Image / MiniMax-H3-Image:** 選んだ内容を英語の文章に直す。`moss-image-prompt-craft` や `minimax-h3-image-prompt-craft` スキルがあれば引き継ぐ。

別のピッカーから続けて使うときは、もう聞かない。

## 流れ

1. `theme` テーマ衣装（メイド・着物・ゴスロリ等）
   - テーマ衣装を選んだら、それだけで全身が決まるので 2〜4（top/bottom/onepiece/outer）は飛ばして 5 の `legwear` へ。
   - ただし `casual`・`streetwear`・`formal clothes`・`sportswear`・`winter clothes`・`goth fashion`・`cyberpunk`・`fantasy`・`cowboy western`・`apron`・`hakama` は、雰囲気や一部の服しか決まらないので飛ばさず 2 へ。
   - スキップしたら普段着コーデとして 2 へ。
2. `top` トップス
3. `bottom` ボトムス — ここで「ワンピースにしたい」と言われたら `onepiece` から引く（top と bottom は採用しない）。最初から「スカートから選びたい」と指定された場合は、`bottom` のうちスカート系の候補に絞って提示する
4. `outer` アウター
5. `legwear` 脚元
6. `shoes` 靴
7. `item` 小物
8. `color` 柄・素材・飾り（表の分類名は `color` だが、中身は柄・素材・飾り。服の配色は 9 で決める）
9. 配色 — 候補の表は使わない。選んだ服に合う配色を4つ考えて出す（例「白×ベージュ」「黒×赤」）。「おまかせ」「スキップ」も受ける

各ラウンドで:

1. 候補を引く:
   `python <skill-dir>/scripts/pick.py --category <cat> --n 4 --exclude "<これまで提示したタグ>"`
   （使えない環境では `references/outfits.tsv` から自分でランダムに4つ選ぶ）
2. AskUserQuestion で提示。label は日本語名、description は `タグ` ＋一言解説。
   theme/bottom/onepiece/outer/legwear/shoes と配色は1つに絞るので `multiSelect: false`、top・item・color は `multiSelect: true`。
   top は「服1つ＋袖・襟・切り替え1つ」まで（袖・襟・切り替えは `puffy sleeves`、`wide sleeves`、`sleeveless`、`shoulder cutout`、`sailor collar`）。
   第3ラウンドは `--n 3` で引き、4つ目の選択肢を「ワンピースにする」にする。「Other」欄で「スキップ」「別の候補」「ここで終了」と打てることを一言添える。
3. 回答の扱い：選択→採用して次へ／スキップ→次へ／引き直し→除外付き再抽選／終了→まとめへ／自由入力→タグに直して採用。候補が残っていないときは、除外を外して引き直すか、自由入力を頼む。

テーマと合わない候補は引き直す（例: `kimono` に `sneakers`、`yukata` に `thighhighs`、`armor` に `sandals`）。和装なら `tabi` や `geta`、`zouri`、ドレスなら `high heels` のように合うものを優先して混ぜる。

AskUserQuestion が無い環境では、番号付きリスト（1〜4＋「s:スキップ」「r:引き直し」「q:終了」）をテキストで出し、返事を待つ。

## まとめ

1. 採用アイテムの一覧（日本語名と一言）
2. どんなコーデかを2〜3文で（シーン・雰囲気）
3. コピペ用タグ。順番は `テーマ, トップス, ボトムス/ワンピース, アウター, 脚元, 靴, 小物, 柄・素材・飾り`。色は `white shirt, black pleated skirt` のように服のタグの前に付ける（「白い服」だけのタグは無く、付けたほうが色が別の服に移りにくい）。`black pantyhose` や `white thighhighs` のように色が入っているタグには、色を重ねない。
   例 `casual, white off-shoulder shirt, beige long skirt, white cardigan, brown sandals, sun hat, floral print`
4. 相性メモ（色移り対策や重み付け案があれば1〜2行。SDXL系は `(tag:1.2)` 前後、Anima は `(tag:2)` くらい強くしないと効きにくい）

最後に「外見（character-look-picker）・画風・構図も決める？」と一言聞く。すでに決めたものがあれば全部まとめて1本のプロンプトにする。

## メモ

- 説明に「文章で」や「Danbooruのタグではない」とある候補は、タグとしての学習が見込めない。文章を読めるモデル（Anima・MOSS-Image・MiniMax-H3-Image）では文章に入れ、SDXL系では効かないことがあると一言添え、併記している SDXL 系タグがあれば言い換える。
- 候補を増やしたいときは `references/outfits.tsv` に行を追加（列: category, tag, ja_name, description）。
