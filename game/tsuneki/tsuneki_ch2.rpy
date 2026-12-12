## 『愛の形』 常起編 第2章「空白」（常起目線） (tsuneki_ch2.rpy)
## 演出方針：常起から見えない裏側は伏せたまま、すれ違いと不安・疑念が積み上がる描写

label tsuneki_ch2_start:
    $ observed_office_phone = False
    $ asked_about_worries = False

    scene black with dark_cut
    pause 1.0

    centered "{size=32}{color=#d6deeb}第2章　空白{/color}{/size}"
    pause 1.5

## =============================================================================
## シーン1：昼休みのオフィス（遠ざかる距離）
## =============================================================================
label tsuneki_ch2_office:
    $ play_bgm_safe("audio/nine_am.mp3", fadein=1.5)
    scene bg office_morning with slow_dissolve
    pause 0.8

    "あの夜から、数週間が過ぎた。"
    "表面上、俺と智美の関係は何一つ変わっていないはずだった。"
    "同じ職場で働き、すれ違えば穏やかに言葉を交わす。――けれど……"

    pause 0.5
    show tomomi tremble at silhouette_center
    with slow_dissolve
    pause 0.4

    "最近、昼休みのオフィスでパソコンの画面を見つめたまま、思考が霧散している智美をよく見かける。"
    "最近少し濃くなった化粧の下に、わずかに隠しきれない寝不足の影。"

    ts "「智美、顔色悪いよ。大丈夫？」"

    show tomomi tremble at tremble_subtle
    tm "「……あ、つねくん。うーん、ちょっと寝不足なのかな……」"

    "そう言って微笑むけれど、さっきまで何を見つめていたのか、視線のピントが合っていない気がした。"

    ts "「今日のランチ、駅前の新しいパスタ屋に行かない？ 智美が好きそうなクリーム系のメニューがたくさんあるんだよ」"

    show tomomi normal at silhouette_center
    with quick_dissolve

    "俺の誘いに、智美はいつもの完璧な「課長」の微笑みを作って首を横に振った。"

    tm "「ごめんね、つねくん。今日は午後の会議の資料を仕上げなきゃいけなくて……デスクで軽く済ませるわ。また今度ね」"

    ts "「そっか……無理しないでね。ほら、これ、朝買っておいたハーブティー。リラックスできるから飲んで」"

    tm "「ありがとう、いつも優しいのね」"

    hide tomomi with slow_dissolve
    pause 0.4

    "自分の席へ戻りながら、俺はふと智美のデスクの方を振り返った。"
    "彼女はハーブティーに口をつけることもなく、机の端に置かれたスマートフォンばかりを気にしている。"

    menu:
        "少し離れた席から、智美の様子を気にかけ続ける":
            $ observed_office_phone = True

            "通知が鳴るたび、智美の肩が小さく跳ねる。"
            "そして画面を覗き込んだ瞬間、彼女の指が慌ただしく動いた。"
            "……なのに、俺が試しに送ったメッセージを見たときは、ほんの一瞬だけ、どこか落胆したように眉を曇らせた気がした。"
            "（誰かからの連絡を待っているのか……？）"

        "仕事が立て込んでいるのだろうと、目を逸らす":
            $ observed_office_phone = False

            "最近バタバタしている実家からの急ぎの連絡かもしれない。俺がいちいち気にすることじゃない。"
            "そう自分に言い聞かせて、胸の奥の疑念を振り払った。"

## =============================================================================
## シーン2：定時後のすれ違い
## =============================================================================
label tsuneki_ch2_evening:
    scene bg office_morning with dark_cut
    pause 0.7

    "定時になると同時に、智美がさっさと荷物をまとめ始めた。"
    "以前なら、少し残って二人で帰るタイミングを合わせてくれていたのに。"

    show tomomi normal at silhouette_center
    with quick_dissolve

    ts "「あ、智美、もう上がるの？ よかったら少しだけでもお茶して帰らない？」"

    "追いかけて声を掛けると、彼女はバッグのストラップを肩に掛けながら、柔らかく笑った。"

    tm "「ごめんなさい、今日は家の用事があって急いでるの。また連絡するわね」"

    ts "「……うん、分かった。気をつけてね」"

    show tomomi normal at silhouette_fadeout
    pause 0.8
    hide tomomi

    $ play_se_safe("audio/footsteps.wav")
    "寂しさを隠して軽く手を振る俺の前から、智美は逃げるようにオフィスを飛び出していった。"

    pause 0.6
    scene bg street_evening with dark_cut
    pause 0.7

    "それからも、すれ違いは続いた。"
    "『明日、夜に会えないかな？』とメッセージを送れば、"
    "『明日はゴルフ仲間と飲み会の予定入れちゃってて……』と返信が来る。"
    "ようやく約束を取り付けたと思えば、前日になって『急に仕事が入ったの、ごめんね』とキャンセルされる。"

    pause 0.5

    scene bg office_morning with dark_cut
    pause 0.6

    "なのに、会社に行けば嫌でも毎日顔を合わせる。"
    "ある朝、廊下ですれ違ったほんの一瞬――"

    show tomomi tremble at silhouette_left
    with quick_dissolve
    pause 0.4
    show tomomi tremble at silhouette_fadeout
    pause 0.6
    hide tomomi

    "完璧に整えられた化粧の裏に滲む、少し疲れたような横顔。"
    "そして、すれ違いざまにふっと鼻を掠めた、彼女が普段使っていないはずの甘く重い香水の残り香。"
    "「おはよう」と微笑み合うわずか二秒の距離なのに、まるで別の世界の匂いを纏っているかのようだった。"

    pause 0.5
    $ play_bgm_safe("audio/window_seat.mp3", fadein=1.5)
    scene bg cafe with slow_dissolve
    pause 0.6

    "たまにようやく取れた、昼休みの三十分だけの短い時間。"
    show tomomi tremble at silhouette_center
    with slow_dissolve

    "向かい合って座っているはずなのに、智美は手元のカップを冷ましたまま、気だるそうに視線を落としている。"
    "優しい相槌を返してくれるのに、心だけがどこか別の場所へ置き去りにされているような、薄ら寒い空気。"
    "すぐそばにいるのに、手を伸ばしても届かない――そんな寂しさが、日に日に胸の奥へ降り積もっていった。"

    hide tomomi with slow_dissolve
    $ stop_bgm_safe(fadeout=1.5)
    pause 0.5

    scene bg street_evening with dark_cut
    pause 0.7

    "ある夕方、珍しく二人で駅まで歩いたとき、俺は思い切って声を掛けてみた。"

    show tomomi tremble at silhouette_center
    with slow_dissolve

    menu:
        "「最近、何か悩み事とかある？」と踏み込んでみる":
            $ asked_about_worries = True

            ts "「最近、毎日忙しそうだね。……悩み事とか、俺に言いにくいこととかある？」"

            "心配して言ったつもりだった。"
            "けれどその瞬間、智美の眉間がわずかに寄せられ、まるで「しつこい」とでも言いたげな冷たい色が瞳を過った――気がした。"

            show tomomi tremble at tremble_subtle
            tm "「……別にないよ。体調も大丈夫だから、気にしないで」"

            "彼女はすぐに目を伏せて誤魔化した。俺の優しさが、今の彼女には重荷になっていることだけは、痛いほど伝わってきた。"

        "「無理しないで、ゆっくり休んで」と優しく見守ることにする":
            $ asked_about_worries = False

            ts "「本当に忙しそうだね。……無理しないで、ゆっくり休んでね」"

            tm "「……うん。ごめんね、つねくんはいつも優しいね」"

            "優しい言葉を掛ければ掛けるほど、智美は「ごめんね」と謝り、二人の間の見えない壁が厚くなっていくような気がした。"

    hide tomomi with slow_dissolve

## =============================================================================
## シーン3：積もりゆく疑念（常起編・現行完結）
## =============================================================================
label tsuneki_ch2_night:
    $ play_bgm_safe("audio/locked_lodge.mp3", fadein=2.5)
    scene bg room_night with dark_cut
    pause 1.0

    "気づけば、智美と二人でホテルに入ったのは、もう何ヶ月も前のことになっていた。"
    "職場ですれ違うたび、彼女から微かに漂う、見知らぬ煙草の香りや濃密な香水の気配。"
    "けれど俺には、その向こう側で彼女が誰と会い、何をしているのか、確かめる術がなかった。"

    pause 0.6
    scene black with slow_dissolve
    pause 0.6

    $ play_se_safe("audio/heartbeat.wav", count=3)
    "暗闇の中で、スマートフォンの画面だけが冷たく光っている。"
    "連続して誘いを断られたのは、今日で何度目になるだろう。"

    pause 0.5

    "何も見えない。何も分からない。"
    "それなのに、智美が俺の知らない誰かの色に染まっていくのではないかという強い疑念と不安が、毎晩のように胸を締め付ける。"
    "そして――傷つきながらも、その真実を暴きたいと願ってしまう自分の暗い渇きに、俺はただ震えることしかできなかった。"

    pause 1.0
    $ stop_bgm_safe(fadeout=2.0)

    centered "{size=24}{color=#9fb0cc}常起編 第2章「空白」　― 完 ―{/color}{/size}"
    pause 1.6

    menu:
        "第3章「露見」へ進む":
            jump tsuneki_ch3_start

        "保存してタイトル画面に戻る":
            $ save_and_return_to_title()
