## 『愛の形』 美智子編 第3章「罠」 (michiko_ch3.rpy)
## 原作：docs/shapeoflove_story.md 第33章「罠（美智子目線）」ベース

label michiko_ch3_start:
    scene black with dark_cut
    pause 0.8

    centered "{size=32}{color=#d6deeb}第3章　罠{/color}{/size}"
    pause 1.5

    jump michiko_ch3_home_ecstasy

## =============================================================================
## シーン1：夫の視線をスパイスに
## =============================================================================
label michiko_ch3_home_ecstasy:
    $ play_bgm_safe("audio/Shadows_on_the_window.mp3", fadein=2.0)
    scene bg home_bedroom_day with dark_cut
    pause 0.8

    "さらに太く重い銀のピアスへと拡張を遂げてから、私の日常はまったく別次元の刺激に塗り替えられていた。"
    "ショーツを履けば、突き出した突起と武骨な金属の輪郭が布地を突き破りそうなほどくっきりと浮き出る。"
    "人目を忍ぶようにゆったりとしたフレアスカートばかり選ぶようになった。"
    "けれどその奥では、重力そのものを味方につけた金属の塊が、二十四時間休むことなく神経を引っ張り下ろし、揺さぶり続けているのだ。"

    pause 0.4

    "朝、ベッドから起き上がって床に両足を着いただけで、ずしりとした重みに鋭い快感が走る。"
    "私はベッドの端に手をついたまま、その日の最初の小さな絶頂を迎えてしまう。"

    scene bg home_kitchen with slow_dissolve
    "キッチンに立って朝食の味噌汁を作り、お玉を動かすだけの動作で、スカートの奥の金属が振り子のように揺れて内腿に当たる。"
    "その衝撃が、直接脳天へと突き抜けるのだ。"

    $ play_se_safe("audio/heartbeat.wav", count=2)
    show michiko ecstasy at silhouette_center
    show crimson_overlay at crimson_pulse
    with slow_dissolve

    mc "「……っ、はぁ……だめ、歩くだけで……っ」"

    hide michiko with slow_dissolve
    "けれど、私を最も狂わせたのは――同じ屋根の下にいる、夫・常起の視線だった。"

    pause 0.4

    scene bg home_living with slow_dissolve
    show michiko normal at silhouette_left
    show tsuneki normal at silhouette_right
    with quick_dissolve

    "ダイニングの食卓で向かい合う時間。リビングのソファでくつろぐ、すぐ隣の距離。"
    "すぐ目の前にいる夫が、今この瞬間も私のスカートの奥に隠された異常な秘密など知らずに穏やかな視線を向けている。"
    "そう思うだけで、背筋に甘い痺れが駆け上がる。"

    mc "「つねくん、お茶、冷めないうちにどうぞ」"

    "穏やかな妻の微笑みで湯呑みを差し出しながら、テーブルの下で私は両膝をきゅっと強く閉じた。"
    "下着の布地が突き出した突起を押し潰し、重たい金属が神経の束を内側からじわじわと圧迫する。"

    $ play_se_safe("audio/orgasm1.mp3", channel="se2")
    show michiko ecstasy at silhouette_left, tremble_subtle
    with quick_dissolve
    mc "「……んっ、ふぅ……！」"

    ts "「どうした？ どこか痛いの？」"
    show michiko normal at silhouette_left
    with quick_dissolve
    mc "「ううん、ちょっと腰を捻ったみたいで……大丈夫」"

    "心配そうに顔を上げるつねくんの視線を浴びながら、引きつった笑顔で取り繕う。"
    "夫の目の前で、愛液で下着をぐしょぐしょに濡らし、テーブルの下で小刻みに痙攣する危うい綱渡り。"
    "一度その味を知ってしまうと、もう止まらなかった。"

    pause 0.4

    "リビングでつねくんが新聞を広げているすぐ横で、私はソファの角に秘部を押し当てて何度も小さく絶頂する。"

    scene bg home_kitchen with quick_dissolve
    show michiko apron at silhouette_left
    show tsuneki normal at silhouette_right
    with quick_dissolve
    "キッチンで洗い物をしている背後をつねくんが通り過ぎる瞬間、わざと両膝を強く締め付けて声を押し殺す。"

    $ play_se_safe("audio/orgasm2.mp3", channel="se2")
    show michiko ecstasy at silhouette_left, tremble_subtle
    with quick_dissolve
    mc "「ひぐっ……！！ あ、んぅっ……！！」"

    "シンクに両手をついて膝を震わせ、太ももの内側まで愛液を垂らしてイキ狂う私を、つねくんが背後で足を止めてじっと見つめていた。"

    ts "「……美智子？ 顔が真っ赤だぞ。それに……なんだか、甘い匂いがしないか？」"
    mc "「え……っ、あ、お味噌汁の湯気で……のぼせちゃっただけ……」"

    "言い訳をする私の潤んだ瞳と、隠しきれない荒い息遣いを、つねくんはただ無言で見つめ返してくる。"
    "その視線の奥には、疑問だけでなく、どこか暗く艶めかしい熱が揺らめいているように見えた。"

    pause 0.5
    $ stop_se_safe("sound", fadeout=1.0)
    $ stop_se_safe("se2", fadeout=1.0)
    hide crimson_overlay with slow_dissolve
    hide michiko with slow_dissolve
    hide tsuneki with slow_dissolve

    "もう夫は気づいているかもしれない――その背徳的なスリルを極上のスパイスにして、私は家の中で何度もイキ続けた。"

    $ stop_bgm_safe(fadeout=1.6)
    scene black with dark_cut
    pause 0.8

    jump michiko_ch3_trap

## =============================================================================
## シーン2：仕掛けられた餌と琥珀色の雫
## =============================================================================
label michiko_ch3_trap:
    $ play_bgm_safe("audio/locked_lodge.mp3", fadein=2.0)
    scene bg home_bedroom_day with dark_cut
    pause 0.8

    "――その日の昼下がり、パートのシフトが休みだった私は、いつものように慣れた手つきで、つねくんの部屋のクローゼットを開けた。"
    scene ev boston_bag_trap with quick_dissolve
    pause 0.4
    "ボストンバックを開けた瞬間、わずかに息を呑んで動きを止めた。"

    mc "「……あれ……？」"

    "これまで入っていた極太バイブの隣に、さらに一回り太く、ずっしりとした重厚感を放つ最新型のシリコンバイブが収められている。"
    "そして、そのすぐ脇の目につきやすい場所に、これまで見たことのない小さなガラスの小瓶が転がっていた。"
    "カーテンの隙間から差し込む光に透かすと、中にはほんのりと琥珀色に光る、少し粘度の高い透明な液体が満たされている。"

    pause 0.4

    "数日前、丁寧に洗って元の位置に戻したはずだった。それでも、どこかでわずかな痕跡を残してしまっていたのだろう。"
    "（……つねくん、うすうす感づいていたのね……）"
    "不思議と恐怖や動揺は湧いてこなかった。怒るどころか、あえて一回り太いバイブと得体の知れない液体まで用意して差し出している。"
    "――これは紛れもなく、つねくんが私に仕掛けた「罠」だった。"

    menu:
        "夫の関心を『智美』から奪うため、あえて罠に飛び込む":
            $ michiko_stepped_into_trap = True
            "彼は今、職場の『智美』という女性のことで頭がいっぱいになっている。"
            "けれど、もし私がこの罠に自ら飛び込み、使った痕跡を残せば――つねくんの意識を、私の方に引き寄せることができるはずだ。"

        "抗いがたい渇きと暗い好奇心に身を任せて手を伸ばす":
            $ michiko_stepped_into_trap = False
            "つねくんの中に芽生え始めている暗い好奇心と欲望を、すべて私に向けさせたい。"
            "下着の奥では、前へ突き出したクリトリスのピアスが布地に強くこすりつけられ、熱く脈打っていた。"

    pause 0.4

    "私は迷うことなく、一回り太いバイブとローター、そして小さなガラスの小瓶を手に取ると、自分の寝室へと戻り、内側から鍵を掛けた。"
    scene bg home_bedroom_day with slow_dissolve
    "防水シートとバスタオルを敷き詰め、全裸になってベッドの端に腰を下ろす。"
    "小瓶の蓋を開け、とろりとした琥珀色の雫を指先に垂らし、バイブの表面とクリトリス、そして膣の奥まで丁寧に塗り込んだ。"

    pause 0.5
    $ play_se_safe("audio/heartbeat.wav", count=2)
    show crimson_overlay at crimson_pulse
    with slow_dissolve

    "――異変が起きたのは、それからわずか数分後のことだった。"

    mc "「……っ、はぁ……なに、これ……？」"

    "下腹部の奥から、これまで経験したことのない異様な熱が湧き上がってきた。"
    "全身の皮膚の感覚が何十倍にも研ぎ澄まされ、誰にも触れられていない乳首が痛むほどに硬く尖りきる。"
    "そして何より、脳の奥から温かい光が溢れ出すような、底なしの多幸感と安心感が押し寄せてきた。"

    mc "「……ああ……なんだか幸せが溢れてくる……どうしてこんなに……っ！」"

    "私は最大出力のままの小型ローターを、熱く脈打つクリトリスのピアスへと押し当てた。"

    $ play_se_safe("audio/dildo.mp3", count=10)
    mc "「ひぎゃああああああっ！！ だめっ、これ、なにぃぃっ！！」"

    "さらに、一回り太くなった重厚感のあるバイブを、ドロドロに濡れた膣口へと押し当て、最奥へと押し込んだ。"

    $ play_se_safe("audio/orgasm3.mp3", channel="se2")
    mc "「んああああああっ！！ 来るっ、奥に、子宮の奥に当たってるぅぅっ！！」"
    mc "「あぁっ、いぐっ、イグゥゥゥゥゥッ！！ 止まらない、潮が、止まらないぃぃっ！！」"

    "噴水のように噴き出した潮がバスタオルを一瞬で飲み込み、私は何重にも押し寄せる中イキの嵐に翻弄され、獣のように喘ぎ続けた。"

    pause 0.7
    $ stop_se_safe("sound", fadeout=1.2)
    $ stop_se_safe("se2", fadeout=1.2)
    hide crimson_overlay with slow_dissolve

    jump michiko_ch3_aftermath

## =============================================================================
## シーン3：残された痕跡と決意
## =============================================================================
label michiko_ch3_aftermath:
    $ stop_bgm_safe(fadeout=1.6)
    $ play_bgm_safe("audio/Midnight_Sigh.mp3", fadein=2.0)
    scene bg room_night with slow_dissolve
    pause 0.8

    "やがてローターの電池が弱まり、バイブを引き抜いてベッドに横たわったとき、窓の外は夕暮れの茜色に染まり始めていた。"
    "全身の力が抜けた状態でありながら、余韻に包まれた心の奥底から、これまで抑え込んでいた切実な渇望が湧き上がってくる。"

    "（……つねくんに、抱かれたい……）"

    "道具では埋められない、人の肌の温もり。十年以上も遠ざかっていた、つねくんの優しいキスと丁寧な指先。"
    "私は道具を念入りに洗って元の黒いポーチへと戻した。"
    "けれど――小瓶の中身が数ミリ減っていることも、バイブの向きが少し変わっていることも、あえてそのままにしておいた。"
    "つねくんが帰宅してそれを確かめたとき、どんな顔をして私を見つめるのか。"
    "シャワーを浴びて夕食の支度を始めた私は、玄関のドアが開く音を今か今かと待ちわびていた。"

    pause 1.2
    $ stop_bgm_safe(fadeout=2.0)
    scene black with dark_cut
    pause 1.0

    centered "{size=24}{color=#9fb0cc}美智子編 第3章「罠」　― 完 ―{/color}{/size}"
    pause 1.6

    jump michiko_ch4_start
