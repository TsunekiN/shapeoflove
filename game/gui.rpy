## 『愛の形』 GUI設定 (gui.rpy)
## 黒・ダークグレー基調 × 深紅アクセント

init offset = -2

init python:
    gui.init(1280, 720)

    ## 日本語フォントの自動検出（game/fonts/ 内を優先し、なければOS標準フォントを使用）
    import os
    _FONT_CANDIDATES = {
        "gothic": [
            "fonts/SourceHanSans-Regular.otf",
            "fonts/NotoSansJP-Regular.ttf",
            "C:/Windows/Fonts/YuGothM.ttc",
            "C:/Windows/Fonts/meiryo.ttc",
            "C:/Windows/Fonts/msgothic.ttc"
        ],
        "mincho": [
            "fonts/SourceHanSerif-Regular.otf",
            "fonts/NotoSerifJP-Regular.ttf",
            "C:/Windows/Fonts/yumin.ttf",
            "C:/Windows/Fonts/BIZ-UDMinchoM.ttc",
            "C:/Windows/Fonts/msmincho.ttc"
        ],
    }

    def find_font_path(kind="mincho"):
        for _f in _FONT_CANDIDATES.get(kind, _FONT_CANDIDATES["mincho"]):
            if _f.startswith("fonts/"):
                if renpy.loadable(_f):
                    return _f
            elif os.path.exists(_f):
                return _f
        return None

    _init_kind = getattr(persistent, "font_style", None) or "mincho"
    _selected_font = find_font_path(_init_kind) or find_font_path("mincho")
    if _selected_font:
        gui.text_font = _selected_font
        gui.name_text_font = _selected_font
        gui.interface_text_font = _selected_font

## カラーパレット（黒・ダークグレー基調＋深紅）
define gui.accent_color = '#b22234'          ## 深紅アクセント
define gui.idle_color = '#8e8a8a'            ## 非アクティブ文字
define gui.idle_small_color = '#6e6a6a'
define gui.hover_color = '#e0485c'           ## ホバー時の鮮やかな深紅
define gui.selected_color = '#f0eaeb'
define gui.insensitive_color = '#444042'
define gui.muted_color = '#52141e'
define gui.hover_muted_color = '#8b1a2b'
define gui.text_color = '#e4e0dc'            ## 本文オフホワイト
define gui.interface_text_color = '#e4e0dc'

## テキスト・フォントサイズ
define gui.text_size = 24
define gui.name_text_size = 26
define gui.interface_text_size = 22
define gui.label_text_size = 24
define gui.notify_text_size = 18
define gui.title_text_size = 56

## テキストボックス（画面下部・半透明漆黒）
define gui.textbox_height = 200
define gui.textbox_yalign = 1.0

## 名前・セリフ配置
define gui.name_xpos = 200
define gui.name_ypos = 14
define gui.name_xalign = 0.0
define gui.namebox_width = None
define gui.namebox_height = None
define gui.namebox_borders = Borders(8, 4, 8, 4)
define gui.namebox_tile = False

define gui.dialogue_xpos = 200
define gui.dialogue_ypos = 56
define gui.dialogue_width = 880
define gui.dialogue_text_xalign = 0.0

## ボタン・選択肢サイズ
define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(12, 8, 12, 8)
define gui.button_tile = False
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0

define gui.choice_button_width = 760
define gui.choice_button_height = None
define gui.choice_button_borders = Borders(40, 14, 40, 14)
define gui.choice_button_tile = False
define gui.choice_button_text_size = 23
define gui.choice_button_text_xalign = 0.5

## スロット（セーブ・ロード）
define gui.slot_button_width = 276
define gui.slot_button_height = 206
define gui.slot_button_borders = Borders(10, 10, 10, 10)
define gui.slot_button_tile = False
define gui.slot_button_text_size = 15
define gui.slot_button_text_xalign = 0.5
define config.thumbnail_width = 256
define config.thumbnail_height = 144
define gui.file_slot_cols = 3
define gui.file_slot_rows = 2

## ナビゲーション・メニュー配置
define gui.navigation_xpos = 60
define gui.main_menu_background = Solid("#08080a")
define gui.game_menu_background = Solid("#0a0a0d")

## 履歴・スライダー・スクロールバー
define gui.history_height = 140
define gui.history_name_xpos = 160
define gui.history_name_ypos = 0
define gui.history_name_width = 160
define gui.history_name_xalign = 1.0
define gui.history_text_xpos = 185
define gui.history_text_ypos = 2
define gui.history_text_width = 720
define gui.history_text_xalign = 0.0

define gui.bar_size = 18
define gui.scrollbar_size = 12
define gui.slider_size = 18
define gui.unscrollable = "hide"
define gui.language = "unicode"
