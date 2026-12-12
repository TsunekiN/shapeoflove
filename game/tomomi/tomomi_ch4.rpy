## 『愛の形』 智美編 第4章「依存」（智美目線） (tomomi_ch4.rpy)
## 原作第5章「依存」ベース（常起編 第2章「空白」の裏側）

label tomomi_ch4_start:
    $ tried_to_prioritize_tsuneki_ch4 = False
    $ clung_to_love_ch4 = False

    scene black with dark_cut
    pause 1.0

    centered "{size=32}{color=#d6deeb}第4章　依存{/color}{/size}\n\n{size=18}{color=#8c9bb5}― 智美の視点 ―{/color}{/size}"
    pause 1.6

## =============================================================================
## シーン1：日常への侵食と職場の昼休み
## =============================================================================
label tomomi_ch4_office:
    scene bg room_night with slow_dissolve
    pause 0.7

    "昨夜も、結局あの部屋から帰ったのは明け方近くだった。"

    tm "「こんなの……絶対……ダメなのに……」"

    "頭では否定しているのに、体が貪欲に求めるものを拒絶できなくなってきている。"
    "「どうしてこんな男に……」と思いつつ、従順に反応してしまう自分の体が嫌でたまらない。"

    pause 0.5
    "でも、心の奥底では本当は分かっている。"
    "朝、ベッドから起き上がる時に下半身に感じる甘い疼き……。"
    "夜、眠る前に思い返してしまう圧倒的な刺激……。"

    $ play_bgm_safe("audio/nine_am.mp3", fadein=1.5)
    scene bg office_morning with dark_cut
    pause 0.8

    "ここ最近、仕事が手につかない。パソコンの画面を眺めていても全く集中できていない。"
    "つねくんとのデートを楽しみに仕事をしていた時でも、こんなことはなかったのに。"

    show tsuneki normal at silhouette_center
    with slow_dissolve
    pause 0.3

    ts "「智美、顔色悪いよ。大丈夫？」"

    "私の変化に最初に気が付いてくれるのは、いつもつねくんだ。"

    tm "「うーん、ちょっと寝不足なのかな……」"

    "つねくんに心配されているのに、頭の中では昨日の武男とのことを思い出していた。"
    "胸を掴む大きな手、耳元で囁かれた低い声、そして、あの巨大な質量で貫かれた時の衝撃……。"
    "（こんな昼間から……何考えてるの）"

    hide tsuneki with quick_dissolve
    $ play_se_safe("audio/heartbeat.wav", count=2)
    "慌てて席を立ち、トイレの個室に駆け込んで確認すると、膝まで降ろした下着に、糸を引いた大きな染みができていた。"

## =============================================================================
## シーン2：つねくんとのすれ違いとスマホへの執着
## =============================================================================
label tomomi_ch4_cafe:
    $ play_bgm_safe("audio/window_seat.mp3", fadein=1.5)
    scene bg cafe with dark_cut
    pause 0.8

    "最近は、つねくんと会っていても、どこか上の空になってしまうことがある。"

    show tsuneki normal at silhouette_left
    with slow_dissolve

    ts "「智美、今日のレストラン、美味しかったね」"

    tm "「うん……そうだね……」"

    "つねくんとの甘い時間なのに、ふとした瞬間、武男に貫かれるイメージが浮かんでしまう。"
    "頭から追い払おうとしても、体はすでに反応し、奥が甘く疼き始めている。"
    "つねくんの優しいキスを受け止めながら、武男の荒々しいキスと比較してしまっている自分がいる。"

    ts "「智美、どうかしたの？」"

    "つねくんの声で我に返り、慌てて返事をする。"

    tm "「ううん……なんでもない……」"

    hide tsuneki with slow_dissolve
    $ stop_bgm_safe(fadeout=1.5)

    pause 0.5
    scene bg street_evening with dark_cut
    pause 0.7

    "武男に抱かれた後は、つねくんに申し訳ない態度を取ってしまうことがある。"
    "優しい言葉をかけられるたび、胸の奥が痛むのと同時に、どこか面倒に感じてしまっている。"

    if asked_about_worries:
        "「最近、何か悩み事とかある？」と尋ねられ、「……別にないよ」と答えながら、心の中で「しつこい」と言いかけてグッと言葉を飲み込んだ。"
    else:
        "「本当に忙しそうだね。……無理しないで、ゆっくり休んでね」と優しく声をかけられ、胸が痛んで「ごめんね」と謝ることしかできなかった。"

    if observed_office_phone:
        "日中、オフィスでつねくんから労わりのメッセージが届いたときも、武男からだと思って開いてしまい、ほんの一瞬だけ落胆した自分に気づいてぞっとした。"

    "私は、本当にひどい女だ。"

    pause 0.5
    scene ev smartphone_dark with slow_dissolve
    pause 0.7

    "仕事が終わると自然と足が武男のマンションに向かうようになり、つねくんと過ごす時間は減っていった。"
    "『智美、明日の夜、会えないかな？』"
    "嬉しくてたまらないはずのつねくんからのお誘いなのに、深くため息をついて返信する。"
    "『明日はゴルフ仲間と飲み会の予定入れちゃってて……』"
    "『そっか、残念……最近、毎日忙しそうだよね。ゆっくり休んでね』"
    "（つねくん、ごめんね。私、また……）"

    pause 0.4

    "今では、これは恋愛じゃないし、浮気にならないから大丈夫と自分に言い聞かせている。"
    "武男はあくまでセフレ。愛しているのはつねくんだけ。"
    "だから、つねくんには絶対に悟られないようにしなきゃ――。"

    $ play_se_safe("audio/phone_vibe.wav")
    "最近、一日中ずっとスマホばかり気にしている。"
    "武男から連絡がなかったり、そっけない態度をされると、もう飽きられてしまったのかと不安になる。"
    "通知を見てつねくんからだと分かると、少しがっかりしている自分に驚く。"

    menu:
        "つねくんとの約束を優先しようとする":
            $ tried_to_prioritize_tsuneki_ch4 = True

            "つねくんとの関係を大切にしたい気持ちは本物だ。今日こそは武男の誘いを断ろう——"
            "そう決意していたはずなのに、つねくんと楽しく過ごしている最中に武男からメッセージが届いた瞬間、私の指は勝手に返信を打っていた。"

        "武男に捨てられる恐怖に負け、ためらいなく嘘をつく":
            $ tried_to_prioritize_tsuneki_ch4 = False

            "つねくんが不機嫌になっているのも分かっている。けれど、武男に捨てられたらと思うと怖くて仕方がなかった。"

    tm "「ごめん……今日は都合が悪くなっちゃって……また今度にできないかな」"
    "息を吐くように自然と嘘をつき、私は武男のマンションへ向かっていた。"

## =============================================================================
## シーン3：支配と夜の鏡
## =============================================================================
label tomomi_ch4_bedroom:
    $ play_bgm_safe("audio/The_Weight_of_the_Pendulum.mp3", fadein=2.0)
    $ play_se_safe("audio/door.mp3")
    scene bg takeo_bedroom at bg_oppressive_zoom with dark_cut
    pause 0.8

    "武男は自分の立場が強くなっていることを理解しているようだ。意図的に連絡を控えるようになった。"
    "『智美、今日ヒマか？』"
    "私から連絡しようと思っていた矢先にそんなメッセージが来て、喜んでしまう自分が悔しい。"

    show takeo shadow at silhouette_center
    with slow_dissolve

    tk "「次はつねくんといつデートするんだ？」"

    tm "「明後日の夜……」"

    tk "「そうか。最近俺も忙しくて、その日しか空いてないんだよなぁ……」"

    "つねくんにキャンセルのメッセージを送る私を、武男は満足げに見つめていた。"
    "本当に嫌な男。私の気持ちをコントロールして楽しんでいるようだ。"

    hide takeo with quick_dissolve
    $ play_se_safe("audio/heartbeat.wav", count=2)
    show crimson_overlay at crimson_pulse
    with quick_dissolve

    tk "「ほら、智美の大好きなチンポだぞ」"

    $ stop_bgm_safe(fadeout=1.2)
    $ play_se_safe("audio/piston2.mp3")
    $ play_se_safe("audio/teman.mp3", channel="se2")
    "そう言われて犯されながら、ふと見た鏡に映る悦びに満ち溢れた自分の顔が嫌になる。"
    "つねくんには絶対に見られたくない姿なのに、武男には全てさらけ出してしまっている。"
    "自分でも信じられない変貌ぶりだと思う。"

    menu:
        "「つねくんへの愛だけは失わない」と心の中で叫ぶ":
            $ clung_to_love_ch4 = True

            "（愛してるのはつねくんだけ……身体がどれだけ壊されても、心だけは……！）"

        "鏡の中の淫らな自分を否定できず、快楽に沈んでいく":
            $ clung_to_love_ch4 = False

            "もう、どれが本当の私なのかすら分からない。"

    $ play_se_safe("audio/kishimi.mp3", loop=True)
    scene ev bed_takeo at heartbeat_pulse with quick_dissolve
    show crimson_overlay at crimson_pulse
    "激しいピストンと、途切れることのない絶頂の波。"

    $ play_se_safe("audio/piston3.mp3")
    $ play_se_chain(["audio/orgasm2.mp3", "audio/orgasm3.mp3"], channel="se2")
    tm "「あぁぁっ……！ だめっ、また……イッちゃうううっ！！」"

    pause 0.6
    $ stop_se_safe("sound", fadeout=1.2)
    $ stop_se_safe("se2", fadeout=1.2)
    hide crimson_overlay with slow_dissolve

## =============================================================================
## シーン4：化粧の下の葛藤
## =============================================================================
label tomomi_ch4_morning:
    $ play_bgm_safe("audio/locked_lodge.mp3", fadein=2.5)
    scene bg office_morning with dark_cut
    pause 0.9

    "今朝も奥が膨らむほどたっぷりと注ぎ込まれて、ようやく解放された。"
    "シャワーを浴び、寝不足気味の顔をまた化粧でごまかして出社した。"

    pause 0.5

    "毎日犯され、壊されながら、まだ心ではつねくんへの愛を必死に守ろうとしている。"
    "でも、夜になるとあのマンションのドアの前に立っている。"

    pause 0.6

    tm "「私、どうしたらいいの…？」"

    pause 1.0
    $ stop_bgm_safe(fadeout=2.0)

    scene black with dark_cut
    pause 1.0

    centered "{size=24}{color=#9fb0cc}智美編 第4章「依存」　― 完 ―{/color}{/size}"
    pause 1.8

    menu:
        "第5章「刻印」へ進む":
            jump tomomi_ch5_start

        "保存してタイトル画面に戻る":
            $ save_and_return_to_title()
