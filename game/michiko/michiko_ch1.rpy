## 『愛の形』 美智子編 オープニング 〜 第1章「貞淑な妻」 (michiko_ch1.rpy)
## 原作：docs/shapeoflove_story.md 第28章「アナザー・サイド：貞淑な妻（美智子目線／6か月前）」ベース

## =============================================================================
## 美智子編 オープニング
## =============================================================================
label michiko_prologue:
    $ michiko_resisted_pierce = False
    $ michiko_noticed_tsuneki = False
    $ michiko_felt_guilt_vibe = False
    $ michiko_stepped_into_trap = False
    $ michiko_embraced_wedges = False

    scene black with dark_cut
    pause 1.0

    centered "{size=26}{color=#9fb0cc}アナザー・サイド　― 美智子編 ―{/color}{/size}"
    pause 1.4

    "同じ家の食卓で、同じ屋根の下で、十年以上も触れ合うことのなかった夫婦。"
    "夫・常起が智美という女性に心を奪われていたその裏側で――"
    "真面目で貞淑な妻・美智子もまた、誰にも言えない秘密を抱えていた。"

    pause 0.8
    jump michiko_ch1_start

## =============================================================================
## 第1章：貞淑な妻（6か月前）
## =============================================================================
label michiko_ch1_start:
    scene black with dark_cut
    pause 0.8

    centered "{size=32}{color=#d6deeb}第1章　貞淑な妻{/color}{/size}\n\n{size=18}{color=#9fb0cc}（6か月前）{/color}{/size}"
    pause 1.5

    jump michiko_ch1_tennis

## =============================================================================
## シーン1：テニスサークルと紳士の仮面
## =============================================================================
label michiko_ch1_tennis:
    $ play_bgm_safe("audio/Sunlight_Through_Canopy.mp3", fadein=2.0)
    scene bg tennis_court with slow_dissolve
    pause 0.8

    "私は昔から、真面目なだけの女だった。"
    "夫の常起と結婚して二十年以上。パートの仕事も、家事も、子育てが一段落した後の穏やかな日常も、すべて波風を立てずに丁寧にこなしてきた。"
    "夫とはもう十年以上も夜の営みがないけれど、夫婦とはそういうものだと自分に言い聞かせていた。"

    pause 0.4

    "そんな私の唯一の息抜きが、週に一度通っているテニスサークルだった。"
    "武男と出会ったのは、半年ほど前に開かれた他サークルとの合同交流会の場。"
    "大手商社のエリートだという四十歳前後の精悍な男が、懇親会で手持ち無沙汰にしていた私に、爽やかな笑顔で声をかけてきたのだ。"

    show takeo shadow at silhouette_center
    with quick_dissolve

    tk "「先ほどの試合、フォームがとても綺麗でしたね。あなたのような方がいると、コートの空気が華やぎますよ」"

    "お世辞だと分かっていても、女性として褒められることなど思い出せないほど久々だった私は、内心小躍りするくらい嬉しかった。"

    hide takeo with slow_dissolve
    scene bg cafe with slow_dissolve
    pause 0.5

    "やがて練習日程の共有を口実に連絡を取り合うようになり、静かなカフェでお茶をする関係になった。"
    "武男は十歳近く年下でありながらとても紳士的で、私のつまらない日常の話にも真剣に耳を傾けてくれた。"

    $ stop_bgm_safe(fadeout=1.8)

    jump michiko_ch1_first_night

## =============================================================================
## シーン2：一線を越えた夜
## =============================================================================
label michiko_ch1_first_night:
    $ play_bgm_safe("audio/locked_lodge.mp3", fadein=2.0)
    scene bg takeo_living with dark_cut
    pause 0.8

    "一線を越えてしまったのは、知り合って二度目に食事をした夜だった。"
    "「少し酔い覚ましに」と誘われた高級マンションのリビングで、私は抵抗する間もなくソファへと押し倒された。"

    show takeo shadow at silhouette_center
    with quick_dissolve

    mc "「やめてください……私、主人がいるんです……！」"

    "必死に拒絶したのに、武男は焦らすように優しく、それでいて逃げ場を奪うように技巧的なキスで私の呼吸を奪った。"
    "私はそれまで中イキも潮吹きも一度も経験したことがなかった。性交とは夫を受け入れるだけの義務のようなものだと思い込んでいた。"
    "けれど、武男の熱い舌と指先に翻弄され、十年以上も眠っていた身体は驚くほど簡単に愛液を溢れさせてしまった。"

    pause 0.5
    $ play_se_safe("audio/heartbeat.wav", count=2)
    show crimson_overlay at crimson_pulse
    with slow_dissolve

    "そして何より、私の理性を完全に焼き切ったのは、ズボンを下ろした武男の股間に鎮座していた……"
    "人間のものとは思えないほど巨大で、黒光りする肉棒だった。"

    mc "「……そんなの、無理です……入らない……っ！」"
    tk "「力を抜けよ」"

    $ play_se_safe("audio/piston1.mp3")
    "恐怖に震える私に、武男は一変した低い声で囁き、少しずつ、けれど容赦なく最奥へと沈めていった。"
    "十年以上も閉ざされていた狭い膣壁が悲鳴を上げながら押し広げられ、これまで一度も触れられたことのない子宮口を直接突き上げられた瞬間――"

    $ play_se_safe("audio/orgasm1.mp3", channel="se2")
    "私は人生で初めての中イキを経験し、同時に自分でも信じられないほどの勢いで潮を吹き散らして、意識が飛ぶほどの激しい絶頂に叩き落とされたのだ。"

    pause 0.6
    $ stop_se_safe("sound", fadeout=1.0)
    $ stop_se_safe("se2", fadeout=1.0)
    hide crimson_overlay with slow_dissolve
    hide takeo with slow_dissolve

    jump michiko_ch1_piercing

## =============================================================================
## シーン3：三か月の調教と5mmの銀のピアス
## =============================================================================
label michiko_ch1_piercing:
    scene bg takeo_bedroom with dark_cut
    pause 0.8

    "そこからの三か月間は、私にとって地獄であり、同時に甘美な夢の時間だった。"
    "真面目一辺倒だったからこそ、一度タガが外れると歯止めが効かなかった。"
    "夫が会社に行っている昼間や、残業で遅くなる夜、私は良き妻の仮面を脱ぎ捨てて武男の部屋へ駆け込んだ。"

    pause 0.4

    "交際が始まって一か月が過ぎた頃、ベッドの上でぐったりと横たわる私に、武男は冷ややかな微笑みを浮かべて命じた。"

    show takeo shadow at silhouette_center
    with quick_dissolve

    tk "「美智子、お前をもっと俺専用の女に仕上げてやるよ。まず、VIOの脱毛を済ませてツルツルにしてこい」"
    tk "「それが終わったら、俺が予約したスタジオへ行って、クリトリスにピアスを開けるんだ」"

    menu:
        "「痛くて無理」と必死に抗う":
            $ michiko_resisted_pierce = True
            mc "「え……？ ピアスなんて……そんなところに、痛くて無理よ……！」"
            tk "「逆らうなら、もう二度と抱いてやらないぞ」"
            "その冷酷な一言で、私は首を縦に振るしかなかった。"

        "抵抗できず、震えながら頷く":
            $ michiko_resisted_pierce = False
            mc "「……そんな……でも、武男さんが望むなら……」"
            tk "「いい返事だ。お前のその真面目そうな顔の下に、どれほど変態なメスが隠れているか、身体に刻み込んでやる」"

    hide takeo with slow_dissolve
    pause 0.5

    "翌日からの数日間で、私は高級エステサロンへ通い、恥ずかしさに顔を真っ赤にしながらVIOを一本残らず脱毛した。"
    "そして武男が指定したスタジオで脚を広げられ、ツルツルに磨き上げられた股間を晒し、クリトリスにニードルを貫かれた。"

    pause 0.4
    $ play_se_safe("audio/heartbeat.wav", count=2)
    scene ev michiko_takeo with slow_dissolve
    show crimson_overlay at crimson_pulse
    with quick_dissolve

    "けれど、ここからが本当の調教の始まりだった。"
    "ホールが安定し始めた数週間後から、武男はローションを塗った拡張用の棒を使い、私のピアスホールを一段階ずつ無理やり押し広げていった。"
    "最初は細いものから。次に少し太いものへと替えられるたび、神経の集中する突起が内側から引き裂かれる激痛が走る。"
    "そして同時に、それを上回る電流のような快感が脳髄を直撃した。"

    $ play_se_safe("audio/piston2.mp3")
    $ play_se_safe("audio/orgasm2.mp3", channel="se2")
    mc "「ひぎゃああああっ！！ だめっ、太い、太すぎて……っ、イッちゃう、触られただけでイッちゃうううっ！！」"

    "二か月が経つ頃には、ツルツルに脱毛された私の股間には、太さ5mmのずっしりと重たい銀色のピアスが貫通していた。"
    "ホールが拡張されるにつれ、クリトリスそのものが指先ほどの大きさにまで異常に腫れ上がり、内側から押し出されるようにぐっと前へ突き出している。"
    "一度この重みと、布地に擦れるだけで脳天を貫く感覚を覚えてしまった私の身体は、もはや元の小さな穴には戻れなくなっていた。"

    pause 0.5
    $ stop_climax_audio(fadeout=1.0)
    hide crimson_overlay with slow_dissolve

    jump michiko_ch1_abandoned

## =============================================================================
## シーン4：唐突な終わり
## =============================================================================
label michiko_ch1_abandoned:
    $ stop_bgm_safe(fadeout=1.5)
    $ play_bgm_safe("audio/Midnight_Sigh.mp3", fadein=2.0)
    scene bg takeo_living with dark_cut
    pause 0.8

    "……終わりは、あまりにも唐突に訪れた。"
    "私が武男の指先一つで何度でも潮を吹く「完璧な玩具」に仕上がった、出会ってから三か月目の週末。"
    "いつものようにマンションを訪れた私を、武男は寝室へ連れ込むことなく、冷ややかな目で見下ろした。"

    show takeo shadow at silhouette_center
    with quick_dissolve

    tk "「今日で終わりだ、美智子」"
    mc "「……え？」"
    tk "「お前はもう十分楽しんだ。最初は真面目な人妻が壊れていくのが面白かったが、もう新しい発見がないんだよ」"
    tk "「これからは旦那のところへ戻って、良き妻をやってろ」"

    mc "「待って……嘘でしょ？ 冗談よね、武男さん……っ！」"
    mc "「こんな身体にしておいて……こんな太いピアスまで開けさせておいて、急に捨てるなんて……っ！」"
    tk "「俺は一度終わったゲームは蒸し返さない主義なんだよ。ほら、さっさと帰れ」"

    $ play_se_safe("audio/door.mp3")
    hide takeo with quick_dissolve
    scene bg mansion_door with dark_cut
    pause 0.8

    "マンションの重厚なドアが目の前で閉ざされた瞬間、私は冷たい廊下に一人取り残された。"

    scene bg train_evening with slow_dissolve
    pause 0.6

    "自宅へ帰る電車の中、一歩歩くたびに、5mmのピアスが重たげにずしりと揺れる。"
    "前へ押し出されたクリトリスが下着に強くこすりつけられ、つり革に掴まって立っているだけでも強烈な快楽が走る。"
    "誰にも触れられていないのに勝手に愛液が溢れ出し、太ももを伝っていく。"

    scene bg home_entrance with slow_dissolve
    show michiko shy at silhouette_center
    with quick_dissolve
    pause 0.6

    "玄関のドアを開けると、リビングから十年以上も私に指一本触れない夫・常起の優しい声が聞こえた。"

    ts "「おかえり、美智子。遅かったね」"
    mc "「……ただいま」"

    "私は完璧な妻の微笑みを作って答えながら、スカートの奥で熱く脈打つピアスの重みを強く締め付けた。"
    "武男はもういない。けれど、私の身体に刻まれたこの異常な感度と、決して満たされることのない渇きは、これから先も永遠に私を焼き尽くし続けるのだ。"
    "――それが、孤独な地獄の始まりだった。"

    pause 1.2
    $ stop_bgm_safe(fadeout=2.0)
    scene black with dark_cut
    pause 1.0

    centered "{size=24}{color=#9fb0cc}美智子編 第1章「貞淑な妻」　― 完 ―{/color}{/size}"
    pause 1.6

    jump michiko_ch2_start
