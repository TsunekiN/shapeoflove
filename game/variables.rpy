## 『愛の形』 ゲーム変数・フラグ定義 (variables.rpy)

## =============================================================================
## シナリオ解放・進行管理（永続フラグ）
## =============================================================================
default persistent.tsuneki_cleared = False ## 常起編を完結したか（智美編：答え合わせ解放）
default persistent.tsuneki_is_pure = None  ## 常起編の純愛判定結果（True=純愛寄り / False=NTR興奮寄り）
default persistent.tomomi_cleared = False  ## 智美編を完結したか（美智子編：密かな解放）
default persistent.unlocked_endings = []   ## 到達済みエンディングID一覧
default persistent.font_style = "mincho"  ## 表示フォント（"gothic": ゴシック体 / "mincho": 明朝体）

## =============================================================================
## 常起編 第1章 分岐フラグ（Boolean）
## =============================================================================
default checked_phone = False       ## カフェでスマホの通知・様子に踏み込んだか
default questioned_tomomi = False   ## ホテルで隠し事や違和感に踏み込んだか
default followed_tomomi = False     ## 別れ際に後をつけたか

## =============================================================================
## 常起編 第2章 分岐フラグ（Boolean）
## =============================================================================
default observed_office_phone = False ## オフィスで智美のスマホの反応に気づいたか
default asked_about_worries = False   ## 智美に「悩み事はあるか」と踏み込んだか

## =============================================================================
## 常起編 第3章 分岐フラグ（Boolean）
## =============================================================================
default embraced_tomomi_ch3 = False   ## 露見後、泣き崩れる智美を強く抱き寄せたか（True=純愛 / False=動揺・静観）
default resisted_ntr_ch3 = False      ## 自室でNTR検索の衝動を寸前で抑え込んだか（True=純愛 / False=興奮）

## =============================================================================
## 常起編 第4章 分岐フラグ（Boolean）
## =============================================================================
default embraced_scars_ch4 = False    ## 武男に捨てられた後の傷跡ごと受け入れて抱き寄せたか（True=純愛 / False=興奮）
default loved_purely_ch4 = False      ## 行為中、刺青ではなく智美自身を愛し抜いたか（True=純愛 / False=興奮）

## =============================================================================
## 智美編（答え合わせルート） 分岐フラグ（Boolean）
## =============================================================================

## =============================================================================
## 第2章 分岐フラグ（Boolean）
## =============================================================================
default hesitated_at_door = False   ## 武男のマンションのドア前で引き返そうとしたか
default resisted_takeo = False      ## 武男の挑発に言葉で抗おうとしたか
default thought_of_tsuneki_ch2 = False ## 行為の中で常起への想いを手放さなかったか

## =============================================================================
## 第3章 分岐フラグ（Boolean）
## =============================================================================
default hesitated_at_bar = False    ## ゴルフ後のバーの誘いに一瞬迷ったか
default resisted_first_time = False ## マンションで押し倒された際に強く拒絶したか

## =============================================================================
## 第4章 分岐フラグ（Boolean）
## =============================================================================
default resisted_plea_ch4 = False   ## 武男の「言えよ」という要求に最後まで抗おうとしたか
default lingered_on_tsuneki_ch4 = False ## タクシーの帰り道でつねくんの優しさに救いを求めたか

## =============================================================================
## 智美編 第4章「依存」 分岐フラグ（Boolean）
## =============================================================================
default tried_to_prioritize_tsuneki_ch4 = False ## つねくんとの約束を守ろうと葛藤したか
default clung_to_love_ch4 = False   ## 鏡の自分を見てもつねくんへの愛を手放さなかったか

## =============================================================================
## 智美編 第5章「刻印」 分岐フラグ（Boolean）
## =============================================================================
default endured_for_tsuneki_ch5 = False ## 施術中、つねくんを想い痛みに耐え続けたか
default denied_relief_ch5 = False   ## 武男の言葉に芽生えた安堵を否定しようとしたか

## =============================================================================
## 智美編 第6章「露見と残響」 分岐フラグ（Boolean）
## =============================================================================
default clung_to_forgiveness_ch6 = False ## 怒らず抱きしめてくれた常起に縋ったか
default resisted_call_ch6 = False   ## 翌夜の武男の呼び出しに抗おうとしたか

## =============================================================================
## 智美編 第7章「残熱」 分岐フラグ（Boolean）
## =============================================================================
default accepted_end_with_takeo_ch7 = False ## 武男との終わりを受け入れ常起に救いを求めたか（True=常起側 / False=武男側）
default leaned_on_tsuneki_ch7 = False       ## ホテルの夜、常起の優しさに寄り添ったか（True=常起側 / False=武男側）

## =============================================================================
## 美智子編（アナザー・サイド） 分岐フラグ（Boolean）
## =============================================================================
default michiko_resisted_pierce = False     ## ピアスの命令に最後まで抗おうとしたか
default michiko_noticed_tsuneki = False     ## 常起の異変やかつての優しさを強く意識したか
default michiko_felt_guilt_vibe = False     ## バイブを手にした際、常起への罪悪感を覚えたか
default michiko_stepped_into_trap = False   ## 常起の「罠」と知りつつ夫の関心を引くために飛び込んだか
default michiko_embraced_wedges = False     ## 銀の楔（ピアス）を受け入れ、夫婦の深淵を選んだか

## =============================================================================
## キャラクター定義
## =============================================================================
define ts = Character("常起", color="#c6d0de", what_color="#eaedf2")
define tm = Character("智美", color="#c99ca8", what_color="#f0eaec")
define mc = Character("美智子", color="#a99cb8", what_color="#eeeaf2")
define tk = Character("武男", color="#7e8899", what_color="#d6dce6")
define staff = Character("施術者", color="#8c96a6", what_color="#dce2ec")
define artist = Character("彫り師", color="#8c96a6", what_color="#dce2ec")

## 地の文（モノローグ）
define narrator = Character(None, what_color="#e2e6ee")

## =============================================================================
## サウンド・SE 安全再生フック（音声ファイル未配置でもエラーにならない設計）
## =============================================================================
init python:
    renpy.music.register_channel("se2", mixer="sfx", loop=False)

    def play_se_safe(path, channel="sound", loop=False, count=1):
        """audio/ 配下に音声ファイルが存在する場合のみSEを再生する。"""
        if renpy.loadable(path):
            renpy.music.play(path, channel=channel, loop=loop)
            if not loop and count > 1:
                renpy.music.queue([path] * (count - 1), channel=channel)

    def play_se_chain(paths, channel="sound"):
        """複数の効果音を途切れなく連続再生する。"""
        valid = [p for p in paths if renpy.loadable(p)]
        if valid:
            renpy.music.play(valid[0], channel=channel, loop=False)
            if len(valid) > 1:
                renpy.music.queue(valid[1:], channel=channel)

    def stop_se_safe(channel="sound", fadeout=0.6):
        renpy.music.stop(channel=channel, fadeout=fadeout)

    def stop_climax_audio(fadeout=1.2):
        """メインSEチャンネルとサブSEチャンネルを同時にフェードアウト停止する。"""
        stop_se_safe("sound", fadeout=fadeout)
        stop_se_safe("se2", fadeout=fadeout)

    def play_bgm_safe(path, fadein=1.5, fadeout=1.5):
        """audio/ 配下にBGMファイルが存在する場合のみBGMを再生する。"""
        if renpy.loadable(path):
            renpy.music.play(path, fadein=fadein, fadeout=fadeout)

    def stop_bgm_safe(fadeout=1.5):
        renpy.music.stop(fadeout=fadeout)

    def save_and_return_to_title():
        """現在の進行状況をオートセーブ(auto-1)に保存してタイトル画面へ戻る。"""
        renpy.save("auto-1", extra_info=_("中断セーブ"))
        renpy.full_restart()

    def apply_font_style(kind):
        """表示フォント（ゴシック体 / 明朝体）を即時切り替えて保存する。"""
        persistent.font_style = kind
        font_path = find_font_path(kind)
        if font_path:
            gui.text_font = font_path
            gui.name_text_font = font_path
            gui.interface_text_font = font_path
            for sname in ("default", "gui_text", "say_dialogue", "say_label", "button_text", "label_text", "main_menu_button_text"):
                st = getattr(style, sname, None)
                if st is not None:
                    st.font = font_path
            renpy.style.rebuild()
        renpy.save_persistent()
        renpy.restart_interaction()

    def reset_preferences():
        """環境設定（画面・スキップ・フォント・速度・音量）を初期値に戻す。"""
        preferences.fullscreen = False
        preferences.skip_unseen = False
        preferences.skip_after_choices = False
        preferences.text_cps = 32
        preferences.afm_time = 15
        preferences.set_volume("music", 1.0)
        preferences.set_volume("sfx", 1.0)
        apply_font_style("mincho")
        renpy.notify(_("環境設定を初期化しました。"))

    def reset_all_game_data():
        """セーブデータ・既読情報・ルート解放状態をすべて初期化する。"""
        for slot_info in renpy.list_saved_games(fast=True):
            renpy.unlink_save(slot_info[0])
        persistent._clear()
        persistent.tsuneki_cleared = False
        persistent.tsuneki_is_pure = None
        persistent.tomomi_cleared = False
        persistent.unlocked_endings = []
        renpy.save_persistent()
        renpy.full_restart()

    ## 古いセーブデータのロード時にも未定義フラグでエラーにならないよう補完する
    ALL_GAME_FLAGS = (
        "checked_phone",
        "questioned_tomomi",
        "followed_tomomi",
        "observed_office_phone",
        "asked_about_worries",
        "embraced_tomomi_ch3",
        "resisted_ntr_ch3",
        "embraced_scars_ch4",
        "loved_purely_ch4",
        "hesitated_at_door",
        "resisted_takeo",
        "thought_of_tsuneki_ch2",
        "hesitated_at_bar",
        "resisted_first_time",
        "resisted_plea_ch4",
        "lingered_on_tsuneki_ch4",
        "tried_to_prioritize_tsuneki_ch4",
        "clung_to_love_ch4",
        "endured_for_tsuneki_ch5",
        "denied_relief_ch5",
        "clung_to_forgiveness_ch6",
        "resisted_call_ch6",
        "accepted_end_with_takeo_ch7",
        "leaned_on_tsuneki_ch7",
        "michiko_resisted_pierce",
        "michiko_noticed_tsuneki",
        "michiko_felt_guilt_vibe",
        "michiko_stepped_into_trap",
        "michiko_embraced_wedges",
    )

    def _ensure_game_flags():
        for _flag in ALL_GAME_FLAGS:
            if not hasattr(store, _flag):
                setattr(store, _flag, False)

    if _ensure_game_flags not in config.after_load_callbacks:
        config.after_load_callbacks.append(_ensure_game_flags)

    ## エンディング分岐用フラグ群（単一定義）
    TSUNEKI_PURE_FLAGS = (
        "embraced_tomomi_ch3",
        "resisted_ntr_ch3",
        "embraced_scars_ch4",
        "loved_purely_ch4",
    )

    TOMOMI_TSUNEKI_FLAGS = (
        "hesitated_at_bar",
        "resisted_first_time",
        "resisted_plea_ch4",
        "lingered_on_tsuneki_ch4",
        "hesitated_at_door",
        "resisted_takeo",
        "thought_of_tsuneki_ch2",
        "tried_to_prioritize_tsuneki_ch4",
        "clung_to_love_ch4",
        "endured_for_tsuneki_ch5",
        "denied_relief_ch5",
        "clung_to_forgiveness_ch6",
        "resisted_call_ch6",
        "accepted_end_with_takeo_ch7",
        "leaned_on_tsuneki_ch7",
    )

    MICHIKO_BOND_FLAGS = (
        "michiko_noticed_tsuneki",
        "michiko_stepped_into_trap",
        "michiko_embraced_wedges",
    )

    def calc_flag_score(flag_names):
        """指定されたフラグ群のうち True の件数を返す。"""
        return sum(1 for _name in flag_names if getattr(store, _name, False))

    def calc_tsuneki_is_pure():
        """常起編の純愛寄り判定（4項目中2個以上で True）。"""
        return calc_flag_score(TSUNEKI_PURE_FLAGS) >= 2

    def calc_tomomi_is_tsuneki():
        """智美編の常起寄り判定（15項目中過半数8個以上で True）。"""
        return calc_flag_score(TOMOMI_TSUNEKI_FLAGS) >= 8

    def calc_michiko_bond_score():
        """美智子編の結びつきスコア（3項目）を返す。"""
        return calc_flag_score(MICHIKO_BOND_FLAGS)

    def unlock_ending(ending_id):
        """到達済みエンディングIDを永続データへ記録する。"""
        if persistent.unlocked_endings is None:
            persistent.unlocked_endings = []
        if ending_id not in persistent.unlocked_endings:
            persistent.unlocked_endings.append(ending_id)
            renpy.save_persistent()

    def is_ending_unlocked(ending_id):
        """指定エンディングに到達済みかどうかを返す。"""
        return bool(persistent.unlocked_endings and ending_id in persistent.unlocked_endings)

    ENDING_LIST = (
        ("END_A", "END A「切ない開放」", "智美編（常起＝純愛 × 智美＝常起寄り）"),
        ("END_B", "END B「愛の鎖」", "智美編（常起＝NTR興奮 × 智美＝常起寄り）"),
        ("END_C", "END C「境界線」", "智美編（常起＝純愛 × 智美＝武男執着）"),
        ("END_D", "END D「終着駅」", "智美編（常起＝NTR興奮 × 智美＝武男執着）"),
        ("ANOTHER_1", "ANOTHER END I「愛の楔」", "美智子編（銀のピアスを受け入れる）"),
        ("ANOTHER_2", "ANOTHER END II「同じ秘密」", "美智子編（共犯者としての静かな夜）"),
    )

    GALLERY_STILLS = (
        ("ev cafe_phone", "カフェの通知"),
        ("ev parting_back", "雑踏の後ろ姿"),
        ("ev smartphone_dark", "深夜のスマートフォン"),
        ("ev bed_embrace", "ホテルの抱擁"),
        ("tomomi reveal", "刻まれた証"),
        ("ev bed_takeo", "智美と武男"),
        ("ev michiko_takeo", "美智子と武男"),
        ("ev boston_bag", "ボストンバッグ"),
        ("ev boston_bag_trap", "仕掛けられた罠"),
        ("ev michiko_bed", "十年ぶりの抱擁"),
        ("ev kitchen_embrace", "愛の楔・キッチン"),
    )
