## 『愛の形』 UI・スクリーン定義 (screens.rpy)
## 黒・ダークグレー基調 × 深紅アクセント

init offset = -1

## =============================================================================
## スタイル基本設定
## =============================================================================

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    padding (12, 8)
    background None

style button_text:
    properties gui.text_properties("button")

style label_text:
    properties gui.text_properties("label")

style prompt_text:
    properties gui.text_properties("prompt")

style bar:
    ysize gui.bar_size
    left_bar Solid("#8b1a2b")
    right_bar Solid("#242226")

style vbar:
    xsize gui.bar_size
    top_bar Solid("#242226")
    bottom_bar Solid("#8b1a2b")

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Solid("#1a191c")
    thumb Solid("#6b1623")

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Solid("#1a191c")
    thumb Solid("#6b1623")

style slider:
    ysize gui.slider_size
    base_bar Solid("#242226")
    thumb Solid("#b22234")

style vslider:
    xsize gui.slider_size
    base_bar Solid("#242226")
    thumb Solid("#b22234")

## =============================================================================
## 会話ウィンドウ (say)
## =============================================================================

screen say(who, what):
    style_prefix "say"

    window:
        id "window"
        xfill True
        ysize gui.textbox_height
        yalign 1.0
        background Solid("#060810dc")

        ## テキストボックス上辺の控えめな紺銀ライン
        add Solid("#2a354d") xsize 1280 ysize 1 ypos 0

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

    use quick_menu

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label

style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

style namebox:
    xpos gui.name_xpos
    ypos gui.name_ypos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ysize gui.namebox_height
    background Solid("#1a1014cc")
    padding (8, 4)

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    line_spacing 8

## =============================================================================
## クイックメニュー
## =============================================================================

screen quick_menu():
    zorder 100
    if quick_menu:
        hbox:
            style_prefix "quick"
            xalign 0.98
            yalign 0.98
            spacing 12

            textbutton _("履歴") action ShowMenu('history')
            textbutton _("スキップ") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("オート") action Preference("auto-forward", "toggle")
            textbutton _("セーブ") action ShowMenu('save')
            textbutton _("ロード") action ShowMenu('load')
            textbutton _("設定") action ShowMenu('preferences')

style quick_button is default
style quick_button_text is button_text

style quick_button:
    padding (6, 4)
    background None

style quick_button_text:
    size 15
    idle_color "#787478"
    hover_color "#d85064"
    selected_color "#b22234"

## =============================================================================
## 選択肢スクリーン (choice)
## =============================================================================

screen choice(items):
    style_prefix "choice"

    vbox:
        style_prefix "choice"
        xalign 0.5
        yalign 0.48
        spacing 18

        for i in items:
            textbutton i.caption action i.action

style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_button:
    xsize gui.choice_button_width
    padding (40, 14)
    idle_background Solid("#121216e6")
    hover_background Solid("#2a0c14f0")
    insensitive_background Solid("#0c0c0ea0")

style choice_button_text:
    size gui.choice_button_text_size
    xalign gui.choice_button_text_xalign
    idle_color "#d8d4d0"
    hover_color "#f5e6e8"

## =============================================================================
## メインメニュー（タイトル画面）
## =============================================================================

screen main_menu():
    tag menu

    add Solid("#000000")

    ## 右側2/3にみなとみらいの夜景背景を配置（左側1/3は文字用の黒背景）
    if renpy.loadable("images/bg_hotel_minatomirai.png"):
        add "images/bg_hotel_minatomirai.png" xpos 426 yalign 0.5 alpha 0.85

    ## 左側の深紅の縦ライン
    add Solid("#7a1626") xsize 3 ysize 490 xpos 96 yalign 0.5

    vbox:
        xpos 126
        yalign 0.5
        spacing 8

        text "愛の形" size 68 color "#ece8e4" bold False

        null height 14

        textbutton _("常起編") action Start() style "main_menu_button"

        if persistent.tsuneki_cleared:
            textbutton _("智美編") action Start("tomomi_prologue") style "main_menu_button"

        if persistent.tomomi_cleared:
            textbutton _("美智子編") action Start("michiko_prologue") style "main_menu_secret_button"

        if renpy.can_load("auto-1"):
            textbutton _("つづきから") action FileLoad("1", page="auto", confirm=False) style "main_menu_button"
        else:
            textbutton _("つづきから") action ShowMenu("load") style "main_menu_button"
        textbutton _("ロード") action ShowMenu("load") style "main_menu_button"
        if persistent.tsuneki_cleared:
            textbutton _("チャプター選択") action ShowMenu("chapter_select") style "main_menu_button"
        textbutton _("エンディング一覧") action ShowMenu("ending_list") style "main_menu_button"
        textbutton _("ギャラリー") action ShowMenu("gallery") style "main_menu_button"
        textbutton _("環境設定") action ShowMenu("preferences") style "main_menu_button"
        textbutton _("終了") action Quit(confirm=not main_menu) style "main_menu_button"

    text "v[config.version]" size 14 color "#504c4e" xalign 0.98 yalign 0.97

style main_menu_button is button
style main_menu_button_text is button_text

style main_menu_button:
    padding (12, 4)
    background None

style main_menu_button_text:
    size 24
    idle_color "#9a9496"
    hover_color "#e0485c"
    insensitive_color "#484a52"

style main_menu_secret_button is main_menu_button
style main_menu_secret_button_text is main_menu_button_text

style main_menu_secret_button_text:
    size 22
    idle_color "#6b6268"
    hover_color "#b8687a"

## =============================================================================
## ゲームメニュー共通フレーム & ナビゲーション
## =============================================================================

screen navigation():
    vbox:
        style_prefix "navigation"
        xpos gui.navigation_xpos
        yalign 0.5
        spacing 12

        if main_menu:
            textbutton _("タイトルへ") action ShowMenu("main_menu")
            if persistent.tsuneki_cleared:
                textbutton _("チャプター選択") action ShowMenu("chapter_select")
            textbutton _("エンディング一覧") action ShowMenu("ending_list")
            textbutton _("ギャラリー") action ShowMenu("gallery")
        else:
            textbutton _("ゲームに戻る") action Return()
            textbutton _("セーブ") action ShowMenu("save")

        textbutton _("ロード") action ShowMenu("load")
        textbutton _("環境設定") action ShowMenu("preferences")

        if not main_menu:
            textbutton _("履歴") action ShowMenu("history")
            textbutton _("保存＆タイトルへ") action Function(save_and_return_to_title)

        textbutton _("終了") action Quit()

style navigation_button is button
style navigation_button_text is button_text

style navigation_button:
    padding (8, 4)
    background None

style navigation_button_text:
    size 21
    idle_color "#8e8a8a"
    hover_color "#e0485c"
    selected_color "#f0eaeb"

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):
    style_prefix "game_menu"

    add Solid("#09090cf2")
    add Solid("#52141e") xsize 2 ysize 720 xpos 240

    use navigation

    text title size 32 color "#e4e0dc" xpos 280 ypos 36

    frame:
        xpos 280
        ypos 96
        xsize 940
        ysize 580
        background None

        if scroll == "viewport":
            viewport:
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True
                side_yfill True

                vbox:
                    spacing spacing
                    transclude
        else:
            transclude

## =============================================================================
## セーブ / ロード
## =============================================================================

screen save():
    tag menu
    use file_slots(_("セーブ"))

screen load():
    tag menu
    use file_slots(_("ロード"))

screen file_slots(title):
    default page_name_value = FilePageNameInputValue(pattern=_("ページ {}"), auto=_("オートセーブ"), quick=_("クイックセーブ"))

    use game_menu(title):
        vbox:
            spacing 16
            xfill True

            hbox:
                xalign 0.5
                spacing 18
                textbutton _("<") action FilePagePrevious()
                textbutton _("Auto") action FilePage("auto")
                for page in range(1, 7):
                    textbutton "[page]" action FilePage(page)
                textbutton _(">") action FilePageNext()

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"
                xalign 0.5
                spacing 16

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1
                    button:
                        action FileAction(slot)
                        has vbox
                        spacing 6

                        add FileScreenshot(slot) xalign 0.5
                        text FileTime(slot, format=_("{#file_time}%Y/%m/%d %H:%M"), empty=_("空きスロット")):
                            style "slot_time_text"
                        text FileSaveName(slot):
                            style "slot_name_text"

style slot_button is button
style slot_button:
    xsize gui.slot_button_width
    ysize gui.slot_button_height
    padding (10, 10)
    idle_background Solid("#141418")
    hover_background Solid("#2a1016")

style slot_time_text is gui_text:
    size 14
    xalign 0.5
    color "#b0acb0"

style slot_name_text is gui_text:
    size 14
    xalign 0.5
    color "#8e8a8a"

## =============================================================================
## 環境設定
## =============================================================================

screen preferences():
    tag menu
    use game_menu(_("環境設定"), scroll="viewport"):
        vbox:
            spacing 24

            hbox:
                spacing 60
                vbox:
                    spacing 10
                    text _("画面モード") size 20 color "#b22234"
                    textbutton _("ウィンドウ") action Preference("display", "window")
                    textbutton _("フルスクリーン") action Preference("display", "fullscreen")

                vbox:
                    spacing 10
                    text _("スキップ") size 20 color "#b22234"
                    textbutton _("未読もスキップ") action Preference("skip", "toggle")
                    textbutton _("選択肢後も継続") action Preference("after choices", "toggle")

                vbox:
                    spacing 10
                    text _("フォント") size 20 color "#b22234"
                    textbutton _("ゴシック体") action Function(apply_font_style, "gothic") selected (persistent.font_style == "gothic")
                    textbutton _("明朝体") action Function(apply_font_style, "mincho") selected (persistent.font_style != "gothic")

            vbox:
                spacing 12
                text _("テキスト表示速度") size 20 color "#b22234"
                bar value Preference("text speed") xsize 460

                text _("オート進行待機時間") size 20 color "#b22234"
                bar value Preference("auto-forward time") xsize 460

                if config.has_music:
                    text _("BGM音量") size 20 color "#b22234"
                    bar value Preference("music volume") xsize 460

                if config.has_sound:
                    text _("効果音音量") size 20 color "#b22234"
                    bar value Preference("sound volume") xsize 460

            vbox:
                spacing 10
                text _("初期化") size 20 color "#b22234"
                hbox:
                    spacing 40
                    textbutton _("環境設定を初期値に戻す") action Confirm(_("環境設定を初期値に戻しますか？"), Function(reset_preferences))
                    textbutton _("セーブデータと進行状況を初期化") action Confirm(_("すべてのセーブデータとルート解放状態を初期化します。\nよろしいですか？"), Function(reset_all_game_data))

## =============================================================================
## 履歴 (history)
## =============================================================================

screen history():
    tag menu
    predict False

    use game_menu(_("履歴"), scroll="viewport", yinitial=1.0, spacing=14):
        for h in _history_list:
            hbox:
                spacing 20
                if h.who:
                    label h.who:
                        xsize 120
                        text_color "#d47a86"
                        text_xalign 1.0
                else:
                    null width 120

                text h.what:
                    xsize 760
                    size 20
                    color "#dad6d2"

        if not _history_list:
            text _("まだ履歴がありません。") size 20 color "#787478"

## =============================================================================
## 確認ダイアログ・通知・スキップ表示
## =============================================================================

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200

    add Solid("#000000b0")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 520
        padding (36, 30)
        background Solid("#121216")

        vbox:
            spacing 26
            xfill True

            text message size 22 xalign 0.5 text_align 0.5 color "#ece8e4"

            hbox:
                xalign 0.5
                spacing 60
                textbutton _("はい") action yes_action text_size 22
                textbutton _("いいえ") action no_action text_size 22

screen notify(message):
    zorder 150
    frame:
        xpos 24
        ypos 124
        padding (14, 8)
        background Solid("#1a0c10dd")
        text "[message!tq]" size 16 color "#e8c8cc"

    timer 2.8 action Hide('notify')

screen skip_indicator():
    zorder 100
    frame:
        xalign 0.98
        ypos 20
        padding (12, 6)
        background Solid("#1a0c10cc")
        text _("スキップ中 >>") size 16 color "#e0485c"

## =============================================================================
## NVL互換（空定義）
## =============================================================================

screen nvl(dialogue, items=None):
    window:
        style "nvl_window"
        has vbox
        for d in dialogue:
            text d.what

## =============================================================================
## チャプター選択 (chapter_select)
## =============================================================================

screen chapter_select():
    tag menu
    use game_menu(_("チャプター選択"), scroll="viewport"):
        vbox:
            spacing 24

            vbox:
                spacing 8
                text _("常起編") size 22 color "#b22234"
                hbox:
                    spacing 16
                    textbutton _("第1章「違和感」") action Start("ch1_start") sensitive persistent.tsuneki_cleared
                    textbutton _("第2章「空白」") action Start("tsuneki_ch2_start") sensitive persistent.tsuneki_cleared
                    textbutton _("第3章「露見」") action Start("tsuneki_ch3_start") sensitive persistent.tsuneki_cleared
                    textbutton _("第4章「残熱」") action Start("tsuneki_ch4_start") sensitive persistent.tsuneki_cleared

            if persistent.tsuneki_cleared:
                vbox:
                    spacing 8
                    text _("智美編") size 22 color "#b22234"
                    hbox:
                        spacing 16
                        textbutton _("第1章「仮面」") action Start("tomomi_prologue") sensitive persistent.tomomi_cleared
                        textbutton _("第2章「堕落」") action Start("tomomi_ch2_start") sensitive persistent.tomomi_cleared
                        textbutton _("第3章「甘い蜜」") action Start("tomomi_ch3_start") sensitive persistent.tomomi_cleared
                        textbutton _("第4章「依存」") action Start("tomomi_ch4_start") sensitive persistent.tomomi_cleared
                    hbox:
                        spacing 16
                        textbutton _("第5章「刻印」") action Start("tomomi_ch5_start") sensitive persistent.tomomi_cleared
                        textbutton _("第6章「露見」") action Start("tomomi_ch6_start") sensitive persistent.tomomi_cleared
                        textbutton _("第7章「残熱」") action Start("tomomi_ch7_start") sensitive persistent.tomomi_cleared

            if persistent.tomomi_cleared:
                vbox:
                    spacing 8
                    text _("美智子編（アナザー・サイド）") size 22 color "#b22234"
                    hbox:
                        spacing 16
                        textbutton _("第1章「貞淑な妻」") action Start("michiko_prologue")
                        textbutton _("第2章「渇きと引き出し」") action Start("michiko_ch2_start")
                    hbox:
                        spacing 16
                        textbutton _("第3章「罠と秘密の日常」") action Start("michiko_ch3_start")
                        textbutton _("第4章「同じ刻印・抱擁」") action Start("michiko_ch4_start")

## =============================================================================
## エンディング一覧 (ending_list)
## =============================================================================

screen ending_list():
    tag menu
    python:
        unlocked_count = sum(1 for eid, _t, _d in ENDING_LIST if is_ending_unlocked(eid))
        total_endings = len(ENDING_LIST)

    use game_menu(_("エンディング一覧"), scroll="viewport"):
        vbox:
            spacing 18

            text _("到達状況：[unlocked_count] / [total_endings]") size 20 color "#b22234"

            for eid, title, desc in ENDING_LIST:
                $ hidden_secret = eid.startswith("ANOTHER_") and not persistent.tomomi_cleared
                $ cleared = is_ending_unlocked(eid)
                frame:
                    background "#121216"
                    padding (20, 14)
                    xsize 860
                    vbox:
                        spacing 4
                        hbox:
                            spacing 16
                            if hidden_secret:
                                text "？？？" size 22 color "#504c4e"
                                text _("（未解放）") size 16 color "#504c4e" yalign 0.5
                            elif cleared:
                                text title size 22 color "#e4e0dc"
                                text _("到達済み") size 16 color "#e0485c" yalign 0.5
                            else:
                                text title size 22 color "#6e6a6a"
                                text _("未到達") size 16 color "#504c4e" yalign 0.5
                        if not hidden_secret:
                            text desc size 16 color "#8e8a8a"

## =============================================================================
## イベントスチルギャラリー (gallery)
## =============================================================================

screen gallery():
    tag menu
    python:
        seen_count = sum(1 for img_name, _t in GALLERY_STILLS if renpy.seen_image(img_name))
        total_stills = len(GALLERY_STILLS)
        cols = 3
        rows = (total_stills + cols - 1) // cols

    use game_menu(_("ギャラリー"), scroll="viewport"):
        vbox:
            spacing 18

            text _("収集状況：[seen_count] / [total_stills]") size 20 color "#b22234"

            grid cols rows:
                spacing 16
                for img_name, caption in GALLERY_STILLS:
                    vbox:
                        spacing 6
                        if renpy.seen_image(img_name):
                            button:
                                background "#121216"
                                hover_background "#28141a"
                                padding (4, 4)
                                action Show("gallery_view", img_name=img_name, caption=caption)
                                add Transform(img_name, xsize=268, ysize=151)
                            text caption size 15 color "#c6c0c0" xalign 0.5
                        else:
                            frame:
                                background "#121216"
                                xsize 276
                                ysize 159
                                text "？？？" size 20 color "#504c4e" align (0.5, 0.5)
                            text _("未解放") size 15 color "#504c4e" xalign 0.5

                for _empty in range(cols * rows - total_stills):
                    null

screen gallery_view(img_name, caption):
    modal True
    zorder 200

    add Solid("#000000e6")
    add img_name xalign 0.5 yalign 0.48 fit "contain"

    text caption size 22 color "#e4e0dc" xalign 0.5 yalign 0.94

    key "K_ESCAPE" action Hide("gallery_view")
    key "game_menu" action Hide("gallery_view")
    button:
        xfill True
        yfill True
        background None
        action Hide("gallery_view")
