## 『愛の形』 ゲーム設定 (options.rpy)

define config.name = _("愛の形")
define gui.show_name = True
define config.version = "1.0.0"

define gui.about = _p("""
『愛の形』 — 常起編（全4章）・智美編（全7章）
""")

define build.name = "ShapeOfLove"

## サウンド・BGM設定
define config.has_sound = True
define config.has_music = True
define config.has_voice = False
define config.main_menu_music = "audio/Before_the_Key_Turns.mp3"

## トランジション設定（暗転と「間」を活かす落ち着いたフェード）
define config.enter_transition = Dissolve(0.4)
define config.exit_transition = Dissolve(0.4)
define config.intra_transition = Dissolve(0.3)
define config.after_load_transition = Dissolve(0.4)
define config.end_game_transition = Dissolve(0.8)

## テキストウィンドウの自動表示
define config.window = "auto"
define config.window_show_transition = Dissolve(0.25)
define config.window_hide_transition = Dissolve(0.25)

## デフォルトのテキスト速度・オート進行設定
default preferences.text_cps = 32
default preferences.afm_time = 15

## セーブデータの保存ディレクトリ名
define config.save_directory = "ShapeOfLove-1733060000"

## アイコン・ビルド設定
define config.window_icon = "images/icon.png"

init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('tools/**', None)
    build.classify('docs/**', None)
