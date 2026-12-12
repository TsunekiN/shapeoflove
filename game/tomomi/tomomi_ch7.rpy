## 『愛の形』 智美編 第7章「残熱」（智美目線） (tomomi_ch7.rpy)
## 常起編 第4章「残熱」の裏側：武男との終わり、消えない空洞、みなとみらいの夜

label tomomi_ch7_start:
    $ accepted_end_with_takeo_ch7 = False
    $ leaned_on_tsuneki_ch7 = False

    scene black with dark_cut
    pause 1.0

    centered "{size=32}{color=#d6deeb}第7章　残熱{/color}{/size}"
    pause 1.5

## =============================================================================
## シーン1：温度差と終わり
## =============================================================================
label tomomi_ch7_end_with_takeo:
    $ play_bgm_safe("audio/locked_lodge.mp3", fadein=2.0)
    scene bg takeo_living with dark_cut
    pause 0.9

    "あの人のスマホに映っていたのは、私よりもずっと若い女の笑顔だった。"
    "部屋に入っても、武男はもう私を見ようとはしない。ソファに座ったまま、画面に目を落として小さく笑う。"

    pause 0.5

    show takeo shadow at silhouette_center
    with quick_dissolve

    tk "「安心しろよ。お前はお前で楽しかったから」"

    "――過去形だった。"
    "その一言だけで、胸の奥がゆっくりと冷えていくのが分かった。"

    pause 0.5

    "やがて連絡は途絶え、既読のつかない画面だけが夜の中に残った。"
    "終わる。やっと終われる。――そう思っていたはずなのに。"

    hide takeo with slow_dissolve
    pause 0.6

    $ play_bgm_safe("audio/weight_of_lie.mp3", fadein=2.0)
    scene bg room_night with dark_cut
    pause 0.8

    "夜、ひとりの部屋で目を閉じると、胸の奥にぽっかりと空いた穴が痛む。"
    "解放されたはずの身体は、皮肉なほど熱を忘れられないでいた。"
    "もう、あの人から呼ばれることはないのに。"

    menu:
        "「もう終わったんだ」と現実を受け入れ、つねくんに救いを求める":
            $ accepted_end_with_takeo_ch7 = True

            "長く刺さっていた棘が、ようやく抜け落ちていくような気がした。"
            "震える指でスマホを開き、私はつねくんに「今夜、会える？」と送った。"

        "消えない空洞と熱い疼きを抱えたまま、動けずに夜を見つめる":
            $ accepted_end_with_takeo_ch7 = False

            "捨てられた悔しさよりも、もう二度とあの熱に触れられないことへの飢えが、暗い部屋で静かに脈打っていた。"

    pause 0.6
    scene black with slow_dissolve
    pause 0.6

## =============================================================================
## シーン2：みなとみらいの夜景とバスローブ
## =============================================================================
label tomomi_ch7_minatomirai:
    $ play_bgm_safe("audio/Midnight_Sigh.mp3", fadein=2.0)
    scene bg hotel_minatomirai with dark_cut
    pause 1.0

    "窓の外では、みなとみらいの観覧車が静かに回っていた。"
    "シャワーを終え、バスローブのまま窓際に立つ。冷たいガラスに、ぼんやりと自分の輪郭が滲む。"

    pause 0.5

    "ベッドの端に腰掛けたつねくんの視線を、背中に感じていた。"
    "――あの人は、もういない。それなのに、この身体には消えない印だけが残っている。"

    show tsuneki normal at silhouette_center
    with quick_dissolve

    tm "「……つねくん」"

    "振り返ると、つねくんは少し痛みを堪えるような目で私を見ていた。"

    tm "「見ないで」"

    "そう言いながら、私の手はバスローブの合わせ目を押さえようとはしなかった。"

    pause 0.4

    "つねくんがゆっくりと立ち上がり、私の前に立つ。腰の紐に指が掛かり、布が音もなく床へ落ちた。"
    "冷たい夜気と、室内の柔らかな灯り。胸のピアスも、下腹部の文字も、もう隠すものは何もない。"

    ts "「……戻りたい？」"

    "その問いに、私は答えられなかった。ただ、小さく首を振るしかなかった。"

    if embraced_scars_ch4:
        "つねくんは、傷ついた過去ごと包み込むように、私を強く抱き寄せてくれた。"
        "その腕の温もりに触れた瞬間、張り詰めていた胸の奥がじんわりと解けていく。"
    else:
        "つねくんの腕が私を抱き寄せた。けれど、その震えと呼吸の熱さに、私への憐れみとは違う暗い揺らぎを感じてしまった。"

    pause 0.5
    $ stop_bgm_safe(fadeout=1.5)
    $ play_se_safe("audio/heartbeat.wav", count=2)
    show crimson_overlay at crimson_pulse
    with slow_dissolve

    "つねくんの視線が、私の身体に刻まれた痕跡に吸い寄せられていく。"
    "怖いのに、恥ずかしいのに――誰かに見られて、触れられるたび、作り変えられた身体は勝手に熱を帯びてしまう。"

    tm "「つねくん……見て、触って……。私、もう……止められないの……っ」"

    $ play_se_safe("audio/teman.mp3", channel="se2")
    $ play_se_safe("audio/orgasm1.mp3")
    "銀色のピアスに指が触れただけで、膝が崩れそうになるほど甘い痺れが走った。"

    pause 0.4

    $ play_se_safe("audio/piston1.mp3")
    "シーツの上へ押し倒され、つねくんが私の中へ入ってくる。"
    "以前なら、ただ優しくて穏やかだったはずの熱。けれど今は、過敏になりきった奥に触れるたび、頭が真っ白になるほどの波が押し寄せてくる。"

    $ play_se_safe("audio/piston2.mp3")
    if loved_purely_ch4:
        "つねくんは何度も、私の名前を呼んでくれた。壊れた跡ではなく、私自身を確かめるように。"
    else:
        "つねくんの指が、下腹部の『武男専用肉便器』の文字をゆっくりとなぞった。その背徳の感触に、背筋が凍るほど熱くなった。"

    menu:
        "つねくんの名を呼びながら、その優しさに必死に寄り添う":
            $ leaned_on_tsuneki_ch7 = True

            "（つねくん……お願い、私を消さないで……）"
            "私はつねくんの背中に爪を立て、この温もりだけを手放すまいと必死にしがみついた。"

        "武男が残した熱と刻印の疼きに呑まれ、ただ快楽に身を委ねる":
            $ leaned_on_tsuneki_ch7 = False

            "つねくんに抱かれているはずなのに、身体の奥が別の男の記憶を呼び起こして疼き続ける。私はその歪んだ熱に抗えなかった。"

    $ play_se_safe("audio/kishimi.mp3", loop=True)
    $ play_se_safe("audio/piston3.mp3")
    $ play_se_safe("audio/orgasm3.mp3", channel="se2")

    tm "「んああああっ！ だめっ、つねくん……っ、もう、イクーー……っ！！」"

    pause 0.6
    $ stop_se_safe("sound", fadeout=1.2)
    $ stop_se_safe("se2", fadeout=1.2)
    hide crimson_overlay with slow_dissolve
    hide tsuneki with slow_dissolve

## =============================================================================
## シーン3：残熱の向こう側
## =============================================================================
label tomomi_ch7_afterglow:
    $ play_bgm_safe("audio/weight_of_lie.mp3", fadein=2.5)
    scene bg hotel_minatomirai with slow_dissolve
    pause 1.0

    "行為が終わり、シーツの熱がゆっくりと冷めていく。"
    "つねくんの胸に頬を寄せたまま、私は窓の外の光を見つめていた。"

    pause 0.5

    tm "「……ほんと、めちゃくちゃになっちゃったね」"
    ts "「……うん」"

    "あの男はもういない。それなのに、残された熱も、二人の間に生まれた歪みも、もう消えることはない。"
    "私たちが辿り着く場所は、いったいどこなのだろう。"

    pause 1.0
    $ stop_bgm_safe(fadeout=2.0)

    scene black with dark_cut
    pause 1.0

    centered "{size=24}{color=#9fb0cc}智美編 第7章「残熱」　― 完 ―{/color}{/size}"
    pause 1.8

    jump ending_branch
