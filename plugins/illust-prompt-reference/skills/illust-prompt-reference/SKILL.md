---
name: illust-prompt-reference
description: イラスト・プロンプト リファレンス図鑑（アングル12・ポーズ35・たくし上げポーズ12・表情24・スカート18・魅力アップポーズ16の全117項目）を検索・一覧表示・ランダム提案し、自然言語モデル（MOSS-Image / MiniMax-H3-Image / Anima / Gemini / Flux 等）やタグ系モデル（SDXL / Illustrious / NoobAI / waiANIMA）向けのプロンプトへ整えるスキル。ユーザーが「イラストプロンプト図鑑」「プロンプト図鑑」「たくし上げポーズを提案して」「スカートの種類から選びたい」「魅力アップポーズ」「男に受けるポーズ」「アングルやポーズを英語プロンプトで調べて」「表情プロンプト一覧」「図鑑からプロンプトを作って」などと言ったら必ず使う。Danbooruタグのガチャ形式で一から決めたいときは composition-picker / character-look-picker / outfit-picker / art-style-picker を使う。
argument-hint: [検索語またはカテゴリ] [--model natural|tag]
---

# イラスト・プロンプト リファレンス図鑑

アングル・ポーズ・たくし上げポーズ・表情・スカート・魅力アップポーズの全117項目を収録したリファレンス図鑑（`references/catalog.tsv`）を使い、検索・一覧・ランダム提案・プロンプト組み立てを行うスキル。

既存の Picker 系スキル（Danbooru タグ中心）と異なり、**自然言語の英語表現**と**日本語の具体的な動作・シルエット解説**をセットで扱えるのが特徴。

## 収録カテゴリ

| category | 日本語名 | 件数 | 内容・特徴 |
|----------|----------|-----:|------------|
| `angle` | アングル | 12 | カメラ位置・視点（正面・斜め前・肩越し・真俯瞰・地面スレスレ など） |
| `pose` | ポーズ | 35 | 立ち・座り・ストレッチ・動きのある姿勢 |
| `hem-lift` | たくし上げポーズ | 12 | 裾の持ち方・手の添え方・ひだの向きまで解説付き |
| `expression` | 表情 | 24 | 笑顔・照れ・怒り・泣き・ジト目・てへぺろ など |
| `skirt` | スカート | 18 | 定番のシルエット（6）・裾のデザイン（6）・素材と装飾（6）、解説付き |
| `charm-pose` | 魅力アップポーズ | 16 | 男に受けるポーズ 16選（英語名なし・所作と印象の日本語解説付き） |

> 髪型カテゴリは元図鑑データに未収録のため、髪型を選びたいときは `character-look-picker`（`hairstyle` カテゴリ）を使うか、ユーザーにその旨を案内する。

## スクリプトの使い方

`scripts/lookup.py` で `references/catalog.tsv` を検索・抽出できる（スクリプトが使えない環境では `references/catalog.tsv` を直接読む）。

```bash
# カテゴリ一覧と件数
python3 <skill-dir>/scripts/lookup.py categories

# キーワード検索（日本語名・英語表現・サブカテゴリ・解説文・カテゴリ名を横断検索）
python3 <skill-dir>/scripts/lookup.py search "振り返り"
python3 <skill-dir>/scripts/lookup.py search "skirt" --category skirt

# カテゴリ全件一覧
python3 <skill-dir>/scripts/lookup.py list --category hem-lift

# ランダム提案（重複除外あり）
python3 <skill-dir>/scripts/lookup.py pick --category pose --n 4 --exclude "ターン,頬杖"
```

## 進め方（3つのモード）

ユーザーの依頼に合わせて使い分ける。

### 1. 検索・逆引きモード（「○○の英語プロンプトは？」「座りポーズを探して」）

1. `lookup.py search` で該当項目を引く（該当が少なければ類義語やカテゴリ名でも探す）。
2. ヒットした項目を **日本語名 / 英語表現 / 解説（ある場合）** の見やすい表や箇条書きで返す。
3. 複数ヒットした場合は「どれを使うか」「組み合わせるか」を聞く。

### 2. 一覧・ランダム提案モード（「たくし上げポーズを見せて」「スカートから選びたい」「図鑑からガチャで決めて」）

1. 全件見たいときは `lookup.py list --category <cat>`、絞って提案してほしいときは `lookup.py pick --category <cat> --n 4` を使う。
2. 対話で選ぶ場合は AskUserQuestion（使えない環境では番号付きリスト＋スキップ／引き直し／終了）で提示する。
   - option の label: 日本語名
   - option の description: `en_prompt`（無ければサブカテゴリ）＋解説文
3. 複数カテゴリを順に組み合わせたいときは `angle` → `pose`（または `hem-lift` / `charm-pose`）→ `expression` → `skirt` の順で進める。物理的に両立しない組み合わせ（例: `back view` と正面の細かい表情、座りポーズと立ちの `charm-pose`）は注意を添えるか引き直す。

### 3. プロンプト組み立て・モデル別変換モード

選んだ項目をプロンプトに出すとき、対象モデルが分からなければ最初に1回だけ聞く（すでに会話で分かっていれば聞かない）。

#### A. 自然言語系モデル（MOSS-Image / MiniMax-H3-Image / Anima 自然言語部 / Flux / Gemini 等）
- 図鑑の `en_prompt` と `description` を自然な英文に統合する。
- **`hem-lift`（たくし上げポーズ）**: 短い `en_prompt` だけだと伝わりにくいため、`description` の手の位置・裾の引き方・ひだの流れまで英文に展開する。
  - 例: `diagonal skirt lift` → `pulling one side of her skirt hem diagonally toward her hip, creating flowing diagonal folds`
- **`charm-pose`（魅力アップポーズ）**: `en_prompt` が空なので、`description` の姿勢・重心・視線・手元の所作を具体的な英語描写に訳して組み込む。
  - 例: `振り返り微笑み` → `pausing mid-stride and looking back over her shoulder with a gentle, alluring smile`
- `moss-image-prompt-craft` や `minimax-h3-image-prompt-craft` スキルが使える環境なら、完成プロンプト化をそちらに引き継げる。

#### B. タグ系モデル（SDXL / Illustrious / NoobAI / waiANIMA / Anima タグ部）
- 図鑑の英語表現は自然言語寄りなので、**図鑑の原文**とあわせて **Danbooru 寄りのタグ変換案** を並べて出す（SDXL 系ではそのままでは効きにくい表現があるため）。
- 代表的な変換の目安:
  - `front view` → `straight-on`
  - `side view` → `from side, profile`
  - `back view` → `from behind`
  - `high angle` / `overhead shot` → `from above`
  - `low angle` / `ground-level shot` → `from below`
  - `resting cheek on hand` → `head rest`
  - `sitting on heels` → `seiza`
  - `hugging own legs` → `hugging own legs`（そのまま有効）
  - `diagonal skirt lift` 等 → `skirt lift` または `shirt lift`＋動作の補助タグ
  - `unimpressed stare` → `jitome`
  - `puffed cheeks` → `pout`
  - `playful tongue-out smile` → `tongue out, one eye closed, smile`
  - `bow-detail skirt` → `skirt, waist bow`
- 複雑な動作（`hem-lift` や `charm-pose` の細かい所作）はタグだけで再現しにくいことがあるため、Anima の自然言語部や ControlNet / OpenPose の併用ヒントを1〜2行添える。

## 出力フォーマット（まとめ時）

1. **選んだ図鑑項目**（カテゴリ・日本語名・元の英語表現／解説）
2. **完成イメージ**（1〜2文で場面の雰囲気）
3. **コピペ用プロンプト**（指定モデルに合わせてコードブロックで出力）
   - 自然言語系: 英語フレーズ／英文ブロック
   - タグ系: カンマ区切りタグ（アンダースコアではなくスペース区切り）＋必要なら補助メモ
4. **関連スキル案内**（必要時のみ一言）: 画風は `art-style-picker`、髪型・外見は `character-look-picker`、全身コーデは `outfit-picker`、モデル特化の仕上げは各 `*-prompt-craft` へ引き継ぎ可能。

## 注意事項

- たくし上げポーズや魅力アップポーズをプロンプト化する際は、ユーザーが明示的に指定しない限り全年齢・健全な範囲の描写（裾のひだ・シルエット・しぐさの魅力）に留める。
- 候補を追加したいときは `references/catalog.tsv` に行を足すだけでよい（列: `category`, `category_ja`, `sub`, `ja_name`, `en_prompt`, `description`）。
