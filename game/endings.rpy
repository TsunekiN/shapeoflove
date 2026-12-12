## 『愛の形』 エンディング分岐 & END A〜D (endings.rpy)

## =============================================================================
## エンディング分岐判定 (label ending_branch)
## =============================================================================
label ending_branch:
    python:
        # 1. 常起編「純愛(True) vs NTR興奮(False)」判定
        #    タイトルから智美編を開始した場合も、常起編クリア時に保存した判定を引き継ぐ。
        if persistent.tsuneki_is_pure is not None:
            tsuneki_is_pure = bool(persistent.tsuneki_is_pure)
        else:
            tsuneki_is_pure = calc_tsuneki_is_pure()

        # 2. 智美編「常起寄り(True) vs 武男執着(False)」判定
        tomomi_is_tsuneki = calc_tomomi_is_tsuneki()

    if tsuneki_is_pure and tomomi_is_tsuneki:
        jump ending_a
    elif (not tsuneki_is_pure) and tomomi_is_tsuneki:
        jump ending_b
    elif tsuneki_is_pure and (not tomomi_is_tsuneki):
        jump ending_c
    else:
        jump ending_d


## =============================================================================
## END A：切ない開放（常起＝純愛寄り × 智美＝常起寄り）
## 原作：docs/shapeoflove_episode.md 第25話「切ない解放」ベース
## =============================================================================
label ending_a:
    scene black with dark_cut
    pause 1.0

    centered "{size=32}{color=#d6deeb}END A　切ない開放{/color}{/size}"
    pause 1.5

    $ play_bgm_safe("audio/Midnight_Sigh.mp3", fadein=2.5)
    scene bg room_night with dark_cut
    pause 1.0

    "あの夜以来、私は武男との連絡を完全に絶った。"
    "つねくんを、これ以上傷つけたくなかった。"

    pause 0.6

    "けれど――朝、目を覚ますと同時に、下腹部の奥が熱く疼く。"
    "腫れた先端が下着に擦れるたび、望んでもいない記憶が脳裏を過る。歯を食いしばって、私は息を殺した。"

    pause 0.5
    scene bg office_morning with dark_cut
    pause 0.8

    "会議の最中も、電車の中でも、身体の奥が勝手に収縮して熱を帯びる。"
    "トイレの個室に駆け込み、指を噛んで声を押し殺しても、虚しさは一瞬で戻ってきた。"

    pause 0.7
    scene bg hotel_room with dark_cut
    pause 0.9

    "週末、久しぶりに会ったつねくんは、何も言わずに私を優しく抱きしめてくれた。"

    show tsuneki casual at silhouette_center
    with quick_dissolve

    "けれど、ベッドの中でゆっくり繋がった瞬間――胸が締め付けられた。"
    "（……届かない。作り変えられた身体が、つねくんの優しさを感じきれない……）"

    tm "「つねくん……気持ちいい……」"

    "嘘だった。彼を傷つけないための、必死の演技だった。"
    "行為のあと、私はつねくんの胸に顔を埋め、震える声で囁いた。"

    tm "「もう、あの人とは会わないって決めたの。……私は、つねくんが大好きだから」"

    "つねくんは静かに私の背中を抱きしめ返してくれた。何も聞かず、ただそこにいてくれた。"

    hide tsuneki with slow_dissolve
    pause 0.6

    scene bg room_night with slow_dissolve
    pause 0.8

    "たまに来る武男からのメッセージを、震える指で削除した夜は、ことに苦しい。"
    "それでも私は、鏡の前で微笑む練習をする。"

    tm "「大丈夫……いつか、この疼きに負けない身体になれるように。つねくんと、ちゃんと愛し合えるように……」"

    pause 0.6
    "心は、確かにつねくんだけのもの。"
    "だが、一度刻まれた身体の傷は、これからも静かに疼き続ける。"
    "二人の愛は、切なく、苦しく、それでも寄り添い合う道を歩き続けていく。"

    call ending_outro("END A「切ない開放」", unlock_tomomi=True, ending_id="END_A")


## =============================================================================
## END B：愛の鎖（常起＝NTR興奮寄り × 智美＝常起寄り）
## 原作：docs/shapeoflove_story.md 第25〜27章ベース
## =============================================================================
label ending_b:
    scene black with dark_cut
    pause 1.0

    centered "{size=32}{color=#d6deeb}END B　愛の鎖{/color}{/size}"
    pause 1.5

    $ play_bgm_safe("audio/locked_lodge.mp3", fadein=2.0)
    scene bg hotel_room with dark_cut
    pause 1.0

    "ホテルのドアの鍵が閉まる音。"
    "俺の身体だけでは、あの男に開発されきった智美を満たせない。その悔しさも、彼女を手放せない執着も、とうに限界を超えていた。"

    show tomomi tremble at silhouette_center
    with quick_dissolve

    tm "「……つねくん、それ……？」"

    "鞄から取り出した極太の道具と革のベルトを見て、智美が息を呑む。"
    "俺はいつもの穏やかな微笑みを消し、低い声で命じた。"

    ts "「服を脱げ、智美。今日は俺が、お前のその淫らな体を徹底的に可愛がってやる」"

    pause 0.5
    $ play_se_safe("audio/heartbeat.wav", count=2)
    show crimson_overlay at crimson_pulse
    with slow_dissolve

    $ play_se_safe("audio/dildo.mp3", count=10)
    "冷酷な仮面を被り、道具で限界まで責め立てたあと――俺は震える手で拘束を解き、荒い息をつく智美を後ろから抱きしめた。"

    ts "「……ごめんね、智美。苦しくなかった？」"
    tm "「はぁっ……つねくん……っ、すごく、よかったの……」"

    "――けれど、絶頂の瞬間に智美の瞳の奥を過った「武男の幻影」を、俺は見逃さなかった。"
    "（もっと深く。あの男の記憶すら完全に塗り潰すほど、俺だけのものにしなければ……）"

    $ stop_se_safe("sound", fadeout=1.0)
    hide crimson_overlay with slow_dissolve
    hide tomomi with slow_dissolve
    pause 0.6

    $ play_bgm_safe("audio/Waltz_at_the_Terminal.mp3", fadein=2.5)
    scene bg hotel_minatomirai with dark_cut
    pause 0.9

    "それから三か月後。"
    "数日に一度、俺が彼女の粘膜へ塗り込む琥珀色の雫が、ただのローションではないことを、聡明な智美は最初から察していた。"
    "それでも彼女は、一度も拒まなかった。"

    show ev bed_embrace at heartbeat_pulse
    with slow_dissolve

    tm "「つねくん……早く、ちょうだい……。あなたの腕の中にいないと、もう眠れないの……」"

    "異常な感度と、魂が溶け合うような多幸感。俺が与えなければ、理由のない虚無感に苛まれる身体。"
    "暴力ではなく、「依存」という名の甘美な鎖が、俺たちを結びつけていた。"

    $ play_se_safe("audio/piston3.mp3")
    $ play_se_safe("audio/orgasm3.mp3", channel="se2")

    ts "「智美……お前を壊したのも、救えるのも、世界で俺一人だけだ……っ！」"
    tm "「あっ、いぐっ、つねくんの、いっぱい来てるぅぅっ！！」"

    pause 0.6
    $ stop_se_safe("sound", fadeout=1.2)
    $ stop_se_safe("se2", fadeout=1.2)
    hide ev bed_embrace with slow_dissolve

    scene bg hotel_minatomirai with slow_dissolve
    pause 0.9

    "行為を終え、俺の腕の中で安心しきって眠る智美の寝顔を見つめる。"
    "窓の外では、横浜の港の灯りが穏やかに瞬いていた。"
    "同じ秘密と罪を背負い、決して解けない鎖で結ばれたまま――これが、俺と智美が辿り着いた、たった一つの『愛の形』だった。"

    call ending_outro("END B「愛の鎖」", unlock_tomomi=True, ending_id="END_B")


## =============================================================================
## END C：境界線（常起＝純愛寄り × 智美＝武男執着寄り）
## 原作：docs/shapeoflove_episode.md 第3〜4話「境界線の午後・夜」ベース
## =============================================================================
label ending_c:
    scene black with dark_cut
    pause 1.0

    centered "{size=32}{color=#d6deeb}END C　境界線{/color}{/size}"
    pause 1.5

    $ play_bgm_safe("audio/window_seat.mp3", fadein=2.0)
    scene bg cafe with dark_cut
    pause 0.9

    "日曜日の午後。玄関で夫に微笑みかけてから、私は桜木町のカフェにいた。"
    "向かいの席には、五年前と変わらない優しい笑顔で私を見つめるつねくんがいる。"

    show tsuneki casual at silhouette_center
    with quick_dissolve

    ts "「智美！ お疲れ様。今日もすごく可愛いね」"
    tm "「ごめんね、待たせちゃったかしら？」"

    "――けれど、スカートの奥に隠された現実を、つねくんは知らない。"

    $ play_se_safe("audio/phone_vibe.wav")
    pause 0.4

    "テーブルの上のスマホが光る。『デート楽しんでるか？ プレゼントだ』"
    "直後、秘部に仕込まれたローターが最大出力で震え出した。"

    show crimson_overlay at crimson_pulse
    with quick_dissolve

    tm "「ひっ……！ あ、んっ……！！」"
    ts "「智美？ どうしたの、やっぱり体調悪いんじゃ……」"
    tm "「だ、大丈夫……ちょっと、お手洗いに行ってくるね……！」"

    hide tsuneki with quick_dissolve
    scene bg washroom_mirror with dark_cut
    pause 0.6

    "個室の鍵を閉めた瞬間、私は壁に手をついて崩れ落ち、声を殺して絶頂した。"
    "再び鳴ったスマホから、武男の低い声が響く。『これから俺のマンションに来い』"
    "私は乱れた化粧を直し、改札で手を振るつねくんに微笑み返すと、迷わず反対方向のホームへ向かった。"

    hide crimson_overlay with slow_dissolve
    pause 0.6
    scene black with dark_cut
    pause 0.8

    $ play_bgm_safe("audio/The_Weight_of_the_Pendulum.mp3", fadein=2.0)
    scene bg takeo_bedroom at bg_oppressive_zoom with dark_cut
    pause 0.8

    "武男のマンションに辿り着いた瞬間、張り詰めていた糸が切れた。"
    "玄関で服を剥ぎ取られ、朝まで私を塞いでいた極太のプラグが勢いよく引き抜かれる。"

    show takeo shadow at silhouette_center
    with quick_dissolve

    tk "「随分と溜め込んだな。つねくんの前でイキまくったせいか？」"

    "溢れ出した熱い雫に嘲笑われながら、私は広いベッドの上へ押し倒された。"

    $ play_se_safe("audio/heartbeat.wav", count=2)
    show crimson_overlay at crimson_pulse
    with slow_dissolve

    $ stop_bgm_safe(fadeout=1.2)
    $ play_se_safe("audio/piston1.mp3")
    "前戯すらなく、人間のものとは思えない巨大な質量が一気に奥へと突き入れられる。"
    tm "「んあああああっ！！ おく……っ、あたるぅぅっ！！」"

    scene ev bed_takeo at heartbeat_pulse with quick_dissolve
    $ play_se_safe("audio/kishimi.mp3", loop=True)
    $ play_se_safe("audio/piston2.mp3")
    "子宮口を容赦なく抉り直されるたび、意識が真っ白に飛びそうになる。"
    "つねくんと別れてからの数時間、私は武男の腕の中で何度も潮を吹き、獣のようにイキ狂わされた。"

    $ play_se_safe("audio/piston3.mp3")
    $ play_se_chain(["audio/orgasm2.mp3", "audio/orgasm3.mp3"], channel="se2")
    tm "「だめっ……イッぐ、またイッちゃうううっ！！」"

    "子宮がパンパンに膨らむほど熱い精液を注ぎ込まれ、私の身体は限界の余韻に痙攣し続けた。"

    pause 0.6
    $ stop_climax_audio(fadeout=1.2)
    hide crimson_overlay with slow_dissolve
    hide takeo with slow_dissolve

    tk "「ほら、そろそろ旦那と息子の待つ家に帰る時間だぞ、良き妻さん」"

    pause 0.6
    scene black with dark_cut
    pause 0.8

    $ play_bgm_safe("audio/Shadows_on_the_window.mp3", fadein=2.5)
    scene bg room_night with dark_cut
    pause 0.9

    "自宅のドアを開けたのは、十九時を少し回った頃だった。"
    "リビングから「おかえり」と夫の穏やかな声が返ってくる。鏡に映る私は、優しい母親そのものの顔をしていた。"
    "けれど、フレアスカートの奥では、下着も履かない太ももを、まだ温かい武男の証がゆっくりと伝い落ちている。"

    pause 0.5
    $ play_se_safe("audio/phone_vibe.wav")
    pause 0.4

    "食卓の端に置いたスマホが、二度静かに震えた。"
    "つねくんからの『今日はゆっくり休めた？』と、武男からの『ちゃんと良き母親の顔してるか？』。"
    "私はワインのグラスを傾け、口元に艶やかな笑みを浮かべた。"

    pause 0.6
    "家庭の平穏も、つねくんの純愛も、武男の暴力的な支配も。"
    "そのすべての境界線を軽々と往復する背徳感こそが、今の私を最も深く満たしてくれる極上の蜜だった。"

    call ending_outro("END C「境界線」", unlock_tomomi=True, ending_id="END_C")


## =============================================================================
## END D：終着駅（常起＝NTR興奮寄り × 智美＝武男執着寄り）
## 原作：docs/shapeoflove_episode.md 第20話「終着駅」ベース
## =============================================================================
label ending_d:
    scene black with dark_cut
    pause 1.0

    centered "{size=32}{color=#d6deeb}END D　終着駅{/color}{/size}"
    pause 1.5

    $ play_bgm_safe("audio/locked_lodge.mp3", fadein=2.0)
    scene bg takeo_living with dark_cut
    pause 1.0

    "あれから一年が経った。"
    "表向きは上司と部下、そして恋人同士。けれど、私たちの関係はもう誰にも戻せない場所まで辿り着いていた。"

    pause 0.5

    "武男のマンションのリビング。大きなソファにつねくんを座らせ、私はその前に立っていた。"
    "後ろから武男が私の腰を抱き、耳元で低く笑う。"

    show takeo shadow at silhouette_center
    with quick_dissolve

    tk "「ほら、つねくん。よく見ろよ。お前の大事な智美が、どんな肉便器に堕ちてるか」"
    tm "「つねくん……見ないで……でも、見て……」"

    pause 0.5
    $ play_se_safe("audio/heartbeat.wav", count=2)
    show crimson_overlay at crimson_pulse
    with slow_dissolve

    $ play_se_safe("audio/piston2.mp3")
    "服を脱がされ、つねくんの目の前で後ろから貫かれる。"
    "乳房のピアスが揺れ、過敏になりきった奥を抉られるたび、私は獣のような喘ぎを漏らした。"

    $ play_se_safe("audio/piston3.mp3")
    $ play_se_safe("audio/orgasm3.mp3", channel="se2")
    tm "「つねくん……見て……私、こんなに……イキ狂ってる……！」"

    "ソファのつねくんは、絶望に顔を歪めながらも、涙を浮かべたまま荒い息を吐いていた。"
    "その頬は、隠しきれない暗い興奮で真っ赤に染まっている。"

    tk "「どうだ。これがお前の愛する女だ」"

    "武男の声が響いた瞬間、つねくんは「智美！」と叫びながら限界を迎えた。"

    pause 0.6
    $ stop_climax_audio(fadeout=1.2)
    hide crimson_overlay with slow_dissolve
    hide takeo with slow_dissolve

    $ play_bgm_safe("audio/Waltz_at_the_Terminal.mp3", fadein=2.5)
    scene bg takeo_living with slow_dissolve
    pause 0.9

    "やがて、つねくんは泣きながら私の濡れた太ももに手を伸ばし、優しく撫でてくれた。"

    show tsuneki casual at silhouette_center
    with quick_dissolve

    ts "「智美、愛してるよ。どんな姿でも、全て……」"
    tm "「つねくん、私も大好き。この歪んだ関係でも、ずっと一緒にいて……」"

    "後ろで武男が静かに笑う音。"
    "歪だけど、奇妙に深い絆で結ばれてしまった三人。"
    "――これが、私たちが辿り着いた終着駅。たった一つの『愛の形』。"

    hide tsuneki with slow_dissolve
    call ending_outro("END D「終着駅」", unlock_tomomi=True, ending_id="END_D")

## =============================================================================
## 共通エンディング締め処理
## =============================================================================
label ending_outro(ending_title, unlock_tomomi=False, ending_id=None):
    pause 1.2
    $ stop_bgm_safe(fadeout=2.2)
    scene black with slow_dissolve
    pause 1.0

    centered "{size=24}{color=#9fb0cc}[ending_title]　― 完 ―{/color}{/size}"
    pause 2.0

    if ending_id:
        $ unlock_ending(ending_id)

    if unlock_tomomi:
        $ persistent.tomomi_cleared = True
        $ renpy.save_persistent()

    menu:
        "タイトル画面に戻る":
            $ save_and_return_to_title()
