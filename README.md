# 愛の形（Shape of Love）

Ren'Py で制作されたビジュアルノベルゲームです（解像度: 1280×720 / バージョン: `1.0.0`）。

## 原作について

本ゲームは、`docs/` ディレクトリに格納されている原作小説および設定資料に基づいて制作されています。

- [`docs/shapeoflove_story.md`](docs/shapeoflove_story.md) — 原作小説（本編ストーリー）
- [`docs/shapeoflove_episode.md`](docs/shapeoflove_episode.md) — 原作小説（エピソード編）
- [`docs/character_notes.md`](docs/character_notes.md) — 原作テキストに基づくキャラクター設定・関係性整理ノート

---

## ゲーム仕様

### 1. ストーリー構成（2部構成＋隠しルート）

本作は、主人公「常起」の視点で描かれる**常起編**と、常起編のクリア後に解放される「智美」視点の**智美編**、さらに智美編終了後に密かに解放される**美智子編（アナザー・サイド）**で構成されています。

#### 常起編（全4章）
タイトル画面の「常起編」から開始します。
- プロローグ（[`game/script.rpy`](game/script.rpy)）
- 第1章「違和感」（[`game/tsuneki/tsuneki_ch1.rpy`](game/tsuneki/tsuneki_ch1.rpy)）
- 第2章「空白」（[`game/tsuneki/tsuneki_ch2.rpy`](game/tsuneki/tsuneki_ch2.rpy)）
- 第3章「露見」（[`game/tsuneki/tsuneki_ch3.rpy`](game/tsuneki/tsuneki_ch3.rpy)）
- 第4章「残熱」（[`game/tsuneki/tsuneki_ch4.rpy`](game/tsuneki/tsuneki_ch4.rpy)）

常起編 第4章を完結すると永続フラグ `persistent.tsuneki_cleared` が有効になり、タイトル画面に**「智美編」**が解放されます。

#### 智美編（全7章・答え合わせルート）
常起が見ていた時間の裏側を、智美の一人称視点から描くルートです。
- オープニング 〜 第1章「仮面」（[`game/tomomi/tomomi_ch1.rpy`](game/tomomi/tomomi_ch1.rpy)）
- 第2章「堕落」（[`game/tomomi/tomomi_ch2.rpy`](game/tomomi/tomomi_ch2.rpy)）
- 第3章「甘い蜜」（[`game/tomomi/tomomi_ch3.rpy`](game/tomomi/tomomi_ch3.rpy)）
- 第4章「依存」（[`game/tomomi/tomomi_ch4.rpy`](game/tomomi/tomomi_ch4.rpy)）
- 第5章「刻印」（[`game/tomomi/tomomi_ch5.rpy`](game/tomomi/tomomi_ch5.rpy)）
- 第6章「露見」（[`game/tomomi/tomomi_ch6.rpy`](game/tomomi/tomomi_ch6.rpy)）
- 第7章「残熱」（[`game/tomomi/tomomi_ch7.rpy`](game/tomomi/tomomi_ch7.rpy)）

#### 美智子編（全4章・アナザー・サイド／隠しルート）
智美編のエンディング（END A〜D のいずれか）に到達すると永続フラグ `persistent.tomomi_cleared` が有効になり、タイトル画面に**「美智子編」**が密かに出現します（解放前は非表示）。[`docs/shapeoflove_story.md`](docs/shapeoflove_story.md) の第28章〜第35章（アナザー・サイド）を再構成した内容です。
- オープニング 〜 第1章「貞淑な妻」（[`game/michiko/michiko_ch1.rpy`](game/michiko/michiko_ch1.rpy)）
- 第2章「渇きと引き出し」（[`game/michiko/michiko_ch2.rpy`](game/michiko/michiko_ch2.rpy)）
- 第3章「罠と秘密の日常」（[`game/michiko/michiko_ch3.rpy`](game/michiko/michiko_ch3.rpy)）
- 第4章「同じ刻印・抱擁」（[`game/michiko/michiko_ch4.rpy`](game/michiko/michiko_ch4.rpy)）
  - 選択肢およびフラグ集計により **ANOTHER END I「愛の楔」** / **ANOTHER END II「同じ秘密」** の2種類に分岐します。

---

### 2. 分岐・エンディング仕様

智美編 第7章「残熱」の終了後、[`game/endings.rpy`](game/endings.rpy) の `ending_branch` にて、常起編・智美編それぞれの選択フラグを集計し、**4種類のエンディング（END A〜D）** へ分岐します。

#### 判定ロジック
1. **常起編の傾向（純愛寄り vs NTR興奮寄り）**
   - 対象フラグ（全4個・`TSUNEKI_PURE_FLAGS`）: `embraced_tomomi_ch3`, `resisted_ntr_ch3`, `embraced_scars_ch4`, `loved_purely_ch4`
   - **2個以上**で「純愛寄り」、1個以下で「NTR興奮寄り」と判定されます。常起編クリア時に判定結果を `persistent.tsuneki_is_pure` へ永続保存するため、タイトル画面から「智美編」を開始した場合も常起編の選択傾向が引き継がれます。
   - ※第1〜2章のフラグ（`checked_phone`, `questioned_tomomi`, `followed_tomomi`, `observed_office_phone`, `asked_about_worries`）はシーン内の疑念・踏み込み判定用であり、エンディング集計対象外です。
2. **智美編の傾向（常起寄り vs 武男執着寄り）**
   - 対象フラグ（全15個・`TOMOMI_TSUNEKI_FLAGS`）: `hesitated_at_bar`, `resisted_first_time`, `resisted_plea_ch4`, `lingered_on_tsuneki_ch4`, `hesitated_at_door`, `resisted_takeo`, `thought_of_tsuneki_ch2`, `tried_to_prioritize_tsuneki_ch4`, `clung_to_love_ch4`, `endured_for_tsuneki_ch5`, `denied_relief_ch5`, `clung_to_forgiveness_ch6`, `resisted_call_ch6`, `accepted_end_with_takeo_ch7`, `leaned_on_tsuneki_ch7`
   - 過半数（**8個以上**）で「常起寄り」、7個以下で「武男執着寄り」と判定されます。
3. **美智子編の分岐（ANOTHER END I vs II）**
   - 対象フラグ（全3個・`MICHIKO_BOND_FLAGS`）: `michiko_noticed_tsuneki`, `michiko_stepped_into_trap`, `michiko_embraced_wedges`
   - 第4章ラストで `michiko_embraced_wedges` を選択するか、スコア2個以上で **ANOTHER END I「愛の楔」**、それ以外は **ANOTHER END II「同じ秘密」** へ分岐します。

#### エンディング一覧
| エンディング | タイトル | 分岐条件（常起編 × 智美編） |
| :--- | :--- | :--- |
| **END A** | 切ない開放 | 純愛寄り × 常起寄り |
| **END B** | 愛の鎖 | NTR興奮寄り × 常起寄り |
| **END C** | 境界線 | 純愛寄り × 武男執着寄り |
| **END D** | 終着駅 | NTR興奮寄り × 武男執着寄り |

---

### 3. 主な登場人物（ゲーム内キャラクター定義）

[`game/variables.rpy`](game/variables.rpy) で定義されている主な登場人物は以下の通りです。
- **常起（つねき）**: 本作の主人公（常起編視点）。智美の部下であり、5年来の秘密の恋人。
- **智美（ともみ）**: 常起と同じ職場の課長であり、恋人（智美編視点）。
- **美智子（みちこ）**: 常起の妻。十年以上レスの穏やかな家庭を守る裏で、誰にも言えない秘密を抱える（美智子編視点）。
- **武男（たけお）**: 智美や美智子の心身を侵食していく男。
- **施術者 / 彫り師**: 智美編の特定シーンに登場する人物。

---

### 4. 演出・システム・UI 仕様

- **ビジュアル・演出**（[`game/images.rpy`](game/images.rpy), [`game/transforms.rpy`](game/transforms.rpy)）
  - 『かまいたちの夜』風のシルエット立ち絵、背景・イベントスチル、暗転と「間（ま）」を活かしたトランジション、微振動・心音などの演出を採用しています。
- **UI・デザイン**（[`game/gui.rpy`](game/gui.rpy), [`game/screens.rpy`](game/screens.rpy)）
  - 黒・ダークグレー基調に深紅（`#b22234` / `#e0485c`）をアクセントとした配色。
  - タイトル画面のメニュー: 「常起編」「智美編」（常起編クリア後に表示）「美智子編」（智美編クリア後に控えめな文字色で出現）「つづきから」（オートセーブ `auto-1` 優先ロード）「ロード」「チャプター選択」（常起編クリア後に表示）「エンディング一覧」「ギャラリー」「環境設定」「終了」。
  - **チャプター選択**: クリア済みルートの各章冒頭から直接再開可能（美智子編は解放後に表示）。
  - **エンディング一覧**: 全6エンディング（END A〜D、ANOTHER END I / II）の到達状況を記録・表示（未解放の隠しエンドは「？？？」表示）。
  - **ギャラリー**: ゲーム内で閲覧済みの全11種イベントスチルをサムネイル一覧＆全画面表示で鑑賞可能。
  - ウィンドウアイコン: [`game/images/icon.png`](game/images/icon.png) を設定。
  - 会話中のクイックメニュー: バックログ、スキップ、オート、クイックセーブ／クイックロード、セーブ、設定。
  - セーブスロットは3列×2行（ページ切り替え対応）。
- **フォント設定**
  - デフォルトは**明朝体**（`game/fonts/SourceHanSerif-Regular.otf`、未配置時は OS 標準明朝体へフォールバック）。
  - 環境設定画面から**ゴシック体**（`game/fonts/SourceHanSans-Regular.otf` 等）へ即時切り替えが可能です。
- **サウンド**（[`game/options.rpy`](game/options.rpy), [`game/variables.rpy`](game/variables.rpy)）
  - BGM・効果音あり、ボイスなし（`config.has_voice = False`）。
  - `play_bgm_safe` / `play_se_safe` 等により、`game/audio/` 配下にファイルが存在する場合のみ再生する安全設計となっています。
- **環境設定・初期化**
  - 画面モード（ウィンドウ／フルスクリーン）、スキップ設定、フォント切り替え、テキスト表示速度、オート進行待機時間、BGM／効果音音量の調整、および「環境設定の初期化」「セーブデータと進行状況の初期化」が可能です。

---

## ディレクトリ構成

```text
shapeoflove/
├── README.md                 # 本ファイル
├── docs/                     # 原作小説・設定資料（ビルド対象外）
│   ├── shapeoflove_story.md
│   ├── shapeoflove_episode.md
│   └── character_notes.md
├── game/                     # Ren'Py ゲーム本体
│   ├── options.rpy           # ゲーム基本設定・ビルド設定
│   ├── gui.rpy               # GUIレイアウト・カラー・フォント設定
│   ├── screens.rpy           # 各種スクリーン・メニューUI定義
│   ├── variables.rpy         # フラグ・分岐判定ヘルパー・キャラ定義・音声再生フック
│   ├── images.rpy            # 背景・シルエット・スチル定義
│   ├── transforms.rpy        # シルエット演出・アニメーション定義
│   ├── script.rpy            # プロローグ・開始ラベル
│   ├── endings.rpy           # エンディング分岐・END A〜D・共通締め処理 (`ending_outro`)
│   ├── tsuneki/              # 常起編スクリプト（第1〜4章）
│   ├── tomomi/               # 智美編スクリプト（第1〜7章）
│   ├── michiko/              # 美智子編スクリプト（第1〜4章・隠しルート）
│   ├── audio/                # BGM・効果音ファイル
│   ├── fonts/                # フォントファイル（源ノ明朝 / 源ノ角ゴシック）
│   └── images/               # 背景・立ち絵・スチル画像
└── tools/                    # 開発用補助スクリプト（ビルド対象外）
    ├── generate_sfx.py
    └── process_assets.py
```
