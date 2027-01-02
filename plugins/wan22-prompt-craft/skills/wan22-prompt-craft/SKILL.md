---
name: wan22-prompt-craft
description: Wan2.2（Alibaba製オープンソース動画/画像生成モデル）向けのプロンプトを新規作成・修正・改善するスキル。ユーザーが「Wan2.2のプロンプトを書いて」「動画生成プロンプトを作って」「Wan2.2用に直して」「カメラワークを追加して」「プロンプトが短すぎる」「Wan2.2のプロンプトを改善して」「Wan 2.2」「Wan prompt」などと言った場合に使用する。動画生成AIのプロンプトエンジニアリング全般、ComfyUIでのWan2.2利用、Text-to-Video / Image-to-Video プロンプト、カメラワーク指示、ライティング・カラーグレーディング指定に関する質問や依頼にも積極的に使う。
---

# Wan2.2 プロンプトクラフト

Wan2.2の動画/画像生成プロンプトを作成・修正するためのスキル。FluxやStable Diffusionとは異なるWan2.2固有のプロンプト構造・語彙・ベストプラクティスに基づいて高品質なプロンプトを出力する。

## Wan2.2プロンプトの鉄則

以下の5つのルールは常に守る。

1. **80〜120単語を目指す** — 短すぎるとモデルが不足分を独自に補完してランダムな結果になりやすい（MoE構成の A14B 系モデルはこの傾向がより強い）。逆に長すぎても効果は薄い
2. **カメラワークを明確に指定する** — Pan / Tilt / Dolly / Orbital / Crane / Tracking など。Wan2.2の最大の差別化ポイント
3. **ライティングとカラーグレーディングを含める** — volumetric dusk, teal-and-orange, kodak portra など具体的なスタイルワード
4. **モーションの質感を記述する** — slow-motion, whip-pan, smooth glide, handheld tremor などスピード・深度表現
5. **短いクリップに収める想定で書く** — フレーム数は `4n+1`（61, 81, 97, 121 など）である必要がある。実用上は **81フレーム（16fpsで約5秒）** か **121フレーム（24fpsで約5秒）** の2択を基本にする。Wan2.2はこの長さで最も高品質

## プロンプト構造テンプレート

プロンプトは以下の4パートで構成する。すべてのパートを含める必要はないが、最低でも①②④は含めること。

```
① Opening Scene（シーン設定）
② Camera Movement（カメラワーク）
③ Motion Details（動き・アクションの詳細）
④ Visual Style & Color Grade（映像スタイル・ライティング・カラーグレード・レンズ効果）
```

### パート別の書き方

**① Opening Scene** — 「誰が」「どこで」「何をしている」を簡潔に。スタイルキーワード（cinematic, documentary style, anime style など）を冒頭に置くと効果的。

**② Camera Movement** — カメラワーク語彙表（後述）から選ぶ。方向と速度を明記する。複合カメラワーク（パンしながらドリーインなど）も可。

**③ Motion Details** — 被写体の動き、環境の動き（風、水、煙など）、前景/中景/背景の動きの差を記述すると立体感が出る。

**④ Visual Style & Color Grade** — ライティング（volumetric dusk など）、色調（teal-and-orange, bleach-bypass など）、レンズ効果、フィルムスタイル、HDR設定、フィルムグレインなどをまとめて記述する。

## カメラワーク語彙表

| カメラワーク | プロンプト表現 | 説明 |
|---|---|---|
| パン（左右） | `Camera pans left/right` | 水平方向の首振り |
| チルト（上下） | `Camera tilts up/down` | 垂直方向の首振り |
| ドリー（前後） | `Camera dollies in/out` | 被写体に近づく/離れる |
| トラック（横移動） | `Truck shot moving left/right` | カメラごと水平に平行移動 |
| ペデスタル（昇降） | `Pedestal shot rising/lowering` | カメラ全体が垂直に上下移動 |
| オービタル | `Slow 360° orbital shot` | 被写体を中心に回転 |
| クレーン | `Crane shot rising above...` | 上空へ大きく上昇/下降 |
| ロール（回転） | `Camera rolls clockwise/counterclockwise` | レンズ軸まわりに画面を回転 |
| トラッキング | `Steadily tracking forward` | 動く被写体を追跡移動 |
| ウィップパン | `Aggressive whip-pan` | 高速水平パン（モーションブラー） |
| ウィップティルト | `Fast whip-tilt up/down` | 高速垂直チルトで場面・視線を一気に切替 |
| ドリーズーム | `Dolly zoom (vertigo effect)` | 前進しながらズームアウト等で遠近感を歪め緊張・衝撃を演出 |
| 手持ち | `Handheld tremor` | 揺れによる臨場感・リアリティ |
| ステディカム | `Smooth steadicam shot following...` | 人の目線に近い滑らかな追従移動 |
| 滑らか移動 | `Smooth glide` | 安定した滑らかな移動 |
| ドローン | `Sweeping aerial drone shot` | 上空からダイナミックに俯瞰・滑空 |
| 車載撮影 | `Car mount shot` | 車体に固定し疾走感や車内外の対比を捉える |
| スライダー | `Subtle slider shot gliding horizontally` | 短い距離を精密かつ静かに横移動（人物・物撮りに） |

カメラワークが指示と逆方向に動くことがある。その場合は表現を強化する：
- 弱い: `Camera pans left`
- 強い: `Camera performs a deliberate, smooth pan left across the scene, moving from right to left steadily`

## 基本の映像演出・トランジション語彙表

アクション・アニメ・ミュージックビデオ等で緩急や衝撃を強調したいときに使う：

| 演出 | プロンプト表現 | 効果 |
|---|---|---|
| インパクトフレーム | `high-contrast impact frame flash` | 打撃や爆発の瞬間に高コントラストの閃光フレームを挿入して衝撃を誇張 |
| スミアフレーム | `expressive smear frame motion` | 高速動作の残像を引き伸ばしてスピード感を演出 |
| アフターイメージ | `trailing afterimages` | 高速移動する人物や武器の軌跡に複数の残像を重ねる |
| 目元カットイン | `sharp eye cut-in close-up` | 決意・驚き・発動の瞬間に目元だけのアップを鋭く差し込む |
| シルエット演出 | `dramatic backlit silhouette` | 強い逆光や単色背景で被写体を影だけで際立たせる |
| 漫画風分割カット | `manga split, comic panels layout` | 画面を複数のコマに分割して同時進行や連続アクションを見せる |
| ダイナミックズーム | `rapid dynamic zoom into the subject` | 感情の高まりや衝撃に合わせて一気に被写体へズームする |
| ガラス破砕トランジション | `glass shatter transition` | 画面がガラスのように砕け散って次のシーンへ切り替わる |
| フリーズフレーム | `sudden freeze frame` | 決めポーズや決定的な一瞬で動きをピタッと止める |

## ライティング・カラー語彙表

**ライティング:**
- `volumetric dusk` — ボリューメトリックな夕暮れ
- `harsh noon sun` — 強い正午の太陽
- `neon rim light` — ネオンのリムライト
- `soft backlight` — 柔らかい逆光
- `god rays` — 光芒
- `studio key light` — スタジオのキーライト

**カラーグレーディング:**
- `teal-and-orange` — 映画的なティール&オレンジ
- `bleach-bypass` — 彩度低下のブリーチバイパス
- `kodak portra` — 暖色系フィルム風
- `cinemagraphic HDR` — シネマグラフィックHDR
- `desaturated` — 低彩度

**レンズ・ピント・撮影スタイル:**

| 技法 | プロンプト表現 | 効果・用途 |
|---|---|---|
| 広角レンズ | `wide-angle lens, wide-angle distortion` | 広い画角と強い遠近感で空間の広がり・迫力を強調 |
| 望遠レンズ | `telephoto lens, background compression` | 背景を引き寄せる圧縮効果と大きなボケで被写体を際立たせる |
| 魚眼レンズ | `fisheye lens distortion` | 強い湾曲と超広角でポップ・奇抜・躍動的な画面を作る |
| マクロ撮影 | `macro photography, extreme close-up detail` | 水滴・花・瞳・小物の質感を極近接で精密に捉える |
| 浅い被写界深度 | `shallow depth of field` | 背景を柔らかくぼかして主役に視線を集中させる |
| ディープフォーカス | `deep focus, sharp from foreground to background` | 手前から奥まで画面全体にピントを合わせ空間情報をすべて見せる |
| ラックフォーカス | `smooth rack focus from foreground to background` | ショット内でピントを手前⇔奥へ移動させ視線と物語を誘導（動画向け） |
| スプリットディオプター | `split diopter shot` | 手前と奥の2か所に同時にピントを合わせ映画的な緊張感を生む |
| アナモルフィック | `anamorphic lens, anamorphic bokeh, horizontal lens flare` | 横長シネマの質感・楕円ボケ・水平に伸びるフレアを演出 |
| フィルム質感・光 | `16mm grain`, `lens flare` | フィルムグレインや光の反射でシネマティックな質感を足す |

### 空間・構図語彙（画面設計）

シーンの余白や奥行き・遠近感を明確にしたいときに使う（動画・静止画 `frames=1` 共通）：

| 構図 | プロンプト表現 | 効果 |
|---|---|---|
| ネガティブスペース | `generous negative space` | 主役の周囲に広い余白をとり孤独感・広がり・印象的空間を作る |
| 前景フレーミング | `foreground framing through leaves/window` | 手前の花や枠で被写体を囲み奥行きと引き立て効果を生む |
| レイヤー構図 | `layered composition with foreground, midground, and background` | 前景・中景・遠景を重ねて立体感と深みを出す |
| ルッキングルーム | `looking room in the direction of gaze` | 視線の先に余白をとり「見つめる先」を感じさせる |
| リードルーム | `lead room ahead of moving subject` | 移動方向に余白をとり動きの勢いと次の展開を感じさせる |
| ヘッドルーム | `balanced head room above the subject` | 頭の上に適度な余白をとり圧迫感をなくす |
| 一点透視 | `one-point perspective` | 1つの消失点へ収束させ廊下や道路の奥行きを強調 |
| 二点透視 | `two-point perspective` | 2つの消失点で建物の角や街並みの立体感を引き出す |
| 三点透視 | `three-point perspective` | 3つの消失点で見上げ・見下ろしのダイナミックな遠近感を作る |

## アニメ風プロンプトのコツ

Wan2.2は実写シネマティック系が強みだが、アニメ風の映像も生成できる。ただしFluxやSDXLのようなタグベースではなく、映像演出の言葉で指示するのがポイント。

### スタイル指定キーワード

冒頭に以下のいずれかを置いてアニメ風であることを明示する：
- `Anime-style cinematic scene` — 汎用的なアニメ映像
- `In the style of Japanese animation` — ジブリ〜京アニ的な方向
- `Cel-shaded animation style` — セルシェーディング強調
- `2D animated sequence` — 2Dアニメ感を強調
- `Anime key visual style` — キービジュアル的な一枚絵（frames=1向け）

### アニメ特有の演出語彙

| 表現 | プロンプト | 効果 |
|---|---|---|
| 髪・服のなびき | `hair flowing dramatically in the wind` | アニメ的な動きの誇張 |
| 光の粒子 | `sparkling light particles floating in the air` | 幻想的な演出 |
| 速度線 | `dynamic speed lines in the background` | アクションの躍動感 |
| 桜・花びら | `cherry blossom petals drifting across the frame` | 日本アニメの定番演出 |
| 夕焼けグラデ | `dramatic sunset gradient sky in warm orange and purple` | アニメの印象的な空 |
| レンズフレア | `bright anime-style lens flare` | 光の演出 |
| 感情エフェクト | `soft glow surrounding the character` | キャラクターの存在感強調 |

### アニメ風で避けるべきこと

- `photorealistic` や `RAW photo` など実写系のキーワードは競合するので使わない
- `16mm grain` や `kodak portra` などフィルム系も合わない
- 代わりに `vibrant colors`, `clean lines`, `smooth shading` など絵的な語彙を使う

### アニメ×カメラワークの相性

アニメでもカメラワーク指示は有効。特に以下が効果的：
- **ドリーイン** — キャラクターの感情を強調するクローズアップへの移動
- **パン** — 背景美術を見せる横移動
- **チルトアップ** — 巨大な存在やスケール感の演出
- **スローモーション** — アクションの決めポーズ、感情の高まり

## モーション表現

**スピード:**
- `slow-motion` — スローモーション
- `whip-pan` — 高速パン
- `time-lapse` — タイムラプス
- `handheld tremor` — 手持ちの揺れ
- `smooth glide` — 滑らかな移動

**深度（立体感の演出）:**
前景・中景・背景の動きの差を書く。例: `Foreground grass sways gently while mountains remain still in the background`

## タスク別の対応手順

### 新規プロンプト作成

1. ユーザーからシーンのアイデア（被写体、場所、雰囲気、用途）を確認する
2. T2V（テキストから動画）か I2V（画像から動画）か、または画像生成（frames=1）かを確認する
3. テンプレート構造に従って80〜120単語のプロンプトを作成する
4. 完成したプロンプトを英語で提示する（Wan2.2は英語プロンプトが最も安定）
5. 必要に応じてネガティブプロンプトも提示する（基本は軽量な推奨ネガティブで十分）

### 既存プロンプトの修正・改善

1. ユーザーのプロンプトを受け取る
2. 以下のチェックリストで診断する：
   - [ ] 単語数は80〜120語の範囲か？（短すぎるのが最も多い問題）
   - [ ] カメラワーク指示が含まれているか？
   - [ ] ライティング/カラー指示が具体的か？
   - [ ] モーション表現（速度・深度）があるか？
   - [ ] 前景/背景の記述で立体感が出ているか？
3. 不足しているパートを追加し、改善版を提示する
4. 変更点を箇条書きで説明する

### 画像生成モード（frames=1）

動画モデルなので静止画でも「動画の1フレーム」のように見えることがある。カメラワーク指示は削除または最小限にしたうえで、以下を追加する：
- **実写・シネマティック系**：`photorealistic, natural depth, layered composition, cinematic still frame`
- **アニメ風**（アニメ風プロンプトのコツを参照）：`photorealistic` は使わず、代わりに `anime key visual style, layered composition, natural depth, cinematic still frame` を使う。`16mm grain` や `kodak portra` などフィルム系語彙も避ける

## ネガティブプロンプト

特殊な要件がなければ、以下の軽量なネガティブプロンプトで十分:
```
blurry, ugly, low quality, distorted, deformed
```
中国語版: `模糊，丑陋，低质量，变形，扭曲`

## 出力形式

プロンプトは常に以下の形式で提示する：

```
**Prompt:**
[英語プロンプト本文]

**Negative prompt:**
blurry, ugly, low quality, distorted, deformed

**推奨設定:**
- Mode: T2V / I2V / Image (frames=1)
- Length: [フレーム数、`4n+1` を満たす値] ([秒数])
- Size: [解像度]
```

プロンプト提示後、日本語で各パートの意図や狙いを簡潔に説明する。

## 実践例

詳細な実践例とモデルバリエーションの選び方は `references/examples.md` を参照。カメラワークの組み合わせ例や、ジャンル別テンプレート（アクション、風景、ポートレート、サイバーパンク等）が含まれている。
