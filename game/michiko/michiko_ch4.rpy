## 『愛の形』 美智子編 第4章「同じ刻印・抱擁」 (michiko_ch4.rpy)
## 原作：docs/shapeoflove_story.md 第32章「同じ刻印」＋ 第34章「抱擁」＋ 第35章「愛の楔」ベース

label michiko_ch4_start:
    scene black with dark_cut
    pause 0.8

    centered "{size=32}{color=#d6deeb}第4章　同じ刻印・抱擁{/color}{/size}"
    pause 1.5

    jump michiko_ch4_return

## =============================================================================
## シーン1：帰宅と確認、そして十年ぶりの誘い
## =============================================================================
label michiko_ch4_return:
    $ play_bgm_safe("audio/Shadows_on_the_window.mp3", fadein=2.0)
    scene bg home_living with dark_cut
    pause 0.8

    "玄関のドアが閉まり、つねくんの足音がリビングへ近づいてくる。"
    "昼間に使った琥珀色の雫の余韻が、まだ身体の奥深くで甘く燻り続けていた。"

    mc "「つねくん、おかえり」"

    show michiko normal at silhouette_left
    show tsuneki normal at silhouette_right
    with quick_dissolve

    "リビングへ入ってきたつねくんが、ふと足を止めて私を見つめる。その視線が私の紅潮した頬や潤んだ瞳に留まった。"
    "夕食を終えたつねくんが席を立ち、自室へ向かったとき、私の心臓は耳元で鳴り響くほど早鐘を打っていた。"
    "数分後、リビングへ戻ってきたつねくんの空気は明らかに変わっていた。怒りも軽蔑もない、重く濃密な気配。"

    mc "「お茶、淹れようか？」"
    ts "「……ありがとう、お願いするよ。今日はなんだか、すごく綺麗だね」"

    "その一言が、胸の奥の最後の堰を切った。"
    "十年以上も私を『家族』としてしか見ていなかったつねくんが、一人の『女』として私を見つめている。"

    mc "「……急に、どうしたの……そんなこと言って……」"

    "つねくんの温かい手が伸びてきて、私の華奢な手首をそっと掴んだ。強くはないけれど、決して逃げられない確かな力。"

    ts "「……今夜、少しだけ、そっちの部屋へ行ってもいい？」"
    mc "「……うん……」"

    hide michiko with slow_dissolve
    hide tsuneki with slow_dissolve
    pause 0.6

    jump michiko_ch4_reveal

## =============================================================================
## シーン2：同じ刻印の露見と抱擁
## =============================================================================
label michiko_ch4_reveal:
    $ play_bgm_safe("audio/weight_of_lie.mp3", fadein=2.0)
    scene bg room_night with dark_cut
    pause 0.8

    "寝室のドアが閉まり、内側から鍵が掛けられる音。"
    "ベッドの端に腰掛けた私に、つねくんが歩み寄り、柔らかな頬に手を添えて唇を重ねてきた。"
    "十年ぶりのキス。壊れ物を扱うように優しく、私の呼吸や震えを確かめるようにゆっくりと舌を絡めてくる、つねくんだけの温もり。"

    pause 0.4

    "ブラウスのボタンが一つずつ外され、スカートが脱がされる。"
    "けれど、彼の指が下着の縁に掛かった瞬間、多幸感に酔いしれていた私の思考に、冷たい現実が突き刺さった。"
    "（……だめ……見られたら、すべてが終わってしまう……）"

    pause 0.4
    $ play_se_safe("audio/tension_riser.wav")
    $ play_se_safe("audio/heartbeat.wav", count=2)

    "つねくんが下着を太ももへと滑らせ、寝室の空気が凍りついた。"
    "一本残らず脱毛された白い肌。そして、私が自らの手でさらに拡張を重ねて育て上げてしまったそれが晒される——"
    "指先ほどに肥大化して前へ突き出したクリトリスと、そこを貫く異常なほど太く武骨な銀色のピアス。"

    show michiko normal at silhouette_left
    show tsuneki normal at silhouette_right
    with quick_dissolve

    ts "「……な……なんだ、これは……？」"
    ts "「……これ、どうしたんだよ……いつ、こんなものを……！？」"

    "美智子の知るところではないが、常起にとって、智美の身体に刻まれたピアスを見た夜と同じ衝撃が――"
    "いや、智美のものより明らかに一回りも二回りも太く、暴力的な存在感を放つ金属を目にした戦慄が、常起を貫いていた。"
    "問い詰められた瞬間、目尻から熱い涙が溢れ出し、私は両手で顔を覆った。"

    show michiko shy at silhouette_left, tremble_subtle
    with quick_dissolve

    mc "「……ごめんなさい……っ、見ないで、つねくん……こんな恥ずかしい身体、見られたくないの……っ」"

    "軽蔑される。突き放される。恐怖と自己嫌悪で胸が張り裂けそうだった。"
    "けれど、つねくんは怒鳴らなかった。重い沈黙のあと、彼は静かに呟いた。"

    ts "「……言いたくないなら、聞かないよ」"

    "その掠れた声が落ちた直後――つねくんの温かい指先が、私の股間で光るその太いピアスに、そっと触れた。"

    show crimson_overlay at crimson_pulse
    with slow_dissolve
    $ play_se_safe("audio/orgasm1.mp3")

    mc "「ひぐっ……！！ あ、あぁぁっ……！！」"

    "拒絶されなかったという安堵感と、極限まで高められた感度が溶け合い、私の理性は音を立てて焼き切れた。"

    scene ev michiko_bed with slow_dissolve
    show crimson_overlay at crimson_pulse
    with quick_dissolve

    "ズボンを脱ぎ捨てたつねくんが、私の脚の間に入り込み、張り詰めたモノを入り口へと押し当てる。"

    ts "「……入れるよ……」"
    mc "「……いいよ。来て……っ！」"

    $ play_se_safe("audio/piston2.mp3")
    "ゆっくりと腰が沈み、十年ぶりに彼のモノが私の中へと滑り込んできた。"

    mc "「んああああああっ！！ ……すごいっ、入ってきてるぅぅっ！！」"

    "武男の凶悪な巨根とは違う、愛おしくて馴染み深いサイズと温もりに、涙が出そうになる。"
    "それなのに、昼間に薬によって研ぎ澄まされていた膣壁は、生き物のようにうねり、一滴残らず搾り取ろうと強烈に締め上げた。"

    ts "「っ……なんだ、この締め付けは……っ！！」"

    $ play_se_safe("audio/piston3.mp3")
    $ play_se_safe("audio/orgasm3.mp3", channel="se2")

    "つねくんが十年分の空白を埋めるように深く奥へと打ち付けるたび、私の心と身体は至上の幸福感に溶けていった。"

    mc "「いぐっ、また来るっ！！ 潮、吹いちゃうっ！！ イッちゃうううっ！！」"

    "気付けば、つねくんの首に強くしがみつきながら、噴水のように潮を吹き散らしていた。"
    "私はこれまで経験したことのないほど深く幸せな絶頂の波に飲み込まれていった……"

    pause 0.7
    $ stop_climax_audio(fadeout=1.2)
    hide crimson_overlay with slow_dissolve

    jump michiko_ch4_epilogue

## =============================================================================
## シーン3：銀の楔と選択
## =============================================================================
label michiko_ch4_epilogue:
    $ stop_bgm_safe(fadeout=1.6)
    $ play_bgm_safe("audio/Waltz_at_the_Terminal.mp3", fadein=2.5)
    scene bg room_night with slow_dissolve
    pause 0.8

    "長い痙攣の果てに静寂が訪れ、荒い息をつきながら私の上に覆いかぶさるつねくんの背中に、私は震える腕を回した。"

    mc "「つねくん、ありがとう……私、ずっと、こうしてほしかったの……」"

    "腕の中で静かに目を閉じた私の股間で、妖しく光る太い銀のピアスにつねくんが再び指を触れる。"
    "智美と美智子。常起が愛する二人の女が、同じように銀色のピアスを貫通させているという残酷な符合――偶然なのか、それとも——"
    "そして私自身もまた、火照った身体を噛みしめながら、この重たいピアスが持つ意味について、思いを巡らせるのであった……"

    menu:
        "「このピアスがあるから、つねくんは私を女として見てくれる」――刻印を受け入れる":
            $ michiko_embraced_wedges = True
        "「同じ秘密と罪を抱えて」――言葉にせず、ただ今の温もりに身を委ねる":
            $ michiko_embraced_wedges = False

    jump michiko_ending_branch

## =============================================================================
## 美智子編 エンディング分岐
## =============================================================================
label michiko_ending_branch:
    $ michiko_bond_score = calc_michiko_bond_score()

    if michiko_embraced_wedges or michiko_bond_score >= 2:
        jump michiko_ending_wedge
    else:
        jump michiko_ending_secret

## =============================================================================
## ANOTHER END I：愛の楔（原作：Story 第35章「愛の楔」ベース）
## =============================================================================
label michiko_ending_wedge:
    scene bg room_night with slow_dissolve
    pause 0.8

    "もし私がこのピアスを外して平凡な主婦に戻ってしまえば、つねくんの視線はまた私から離れてしまうだろう。"
    "この重厚なピアスがあるからこそ、つねくんは私を『ただの家族』ではなく、『一人の淫らな女』として求め続けてくれる。"
    "（――あの女以上に、つねくんの記憶に焼き付く身体になりたい。もっと太く、もっと重く……）"

    pause 0.4
    scene bg home_bedroom_day with slow_dissolve

    "私はさらに一回り太い極太のピアスを手に入れると、昼間の寝室で、さらなる拡張へと挑んだ。"
    "ショーツを履けば股間の中央に硬質な金属の形がはっきりと浮き出し、誰の目にも異物の存在が分かるほどになっていた。"

    pause 0.5
    scene bg home_kitchen with dark_cut
    pause 0.8

    "その日の夕方、私はエプロンを締め、キッチンに立って夕食の支度をしていた。"
    "つねくんが帰宅する時刻を少し回った頃、私は鍋の火を弱め、内腿に力を込めてピアスを布地ごと強く押し潰した。"

    show michiko ecstasy at silhouette_center, tremble_subtle
    show crimson_overlay at crimson_pulse
    with quick_dissolve
    $ play_se_safe("audio/orgasm2.mp3")

    mc "「……っ、くぅ……あ、ああぁっ……！！」"

    "キッチンのシンクに両手をつき、愛液が膝の裏まで伝っていくほど激しくイキ震えていた、まさにその瞬間だった。"

    scene bg home_entrance with quick_dissolve
    $ play_se_safe("audio/door.mp3")
    "ガチャ、と玄関のドアが開く音が静かな廊下に響いた。"

    mc "「……っ、あ……つねくん……！」"

    scene bg home_kitchen with quick_dissolve
    hide crimson_overlay with slow_dissolve
    show michiko apron at silhouette_left
    show tsuneki normal at silhouette_right
    with quick_dissolve

    mc "「おかえりなさい、つねくん。今日も一日、お疲れ様」"
    ts "「……ただいま」"

    "その声はいつもより低く掠れていた。つねくんはカウンターの前まで歩み寄ると、私の紅潮した頬と潤んだ瞳を見つめた。"

    ts "「なんだか、すごく顔が赤いね。それに……甘い匂いがするよ」"
    mc "「え……？ そ、そんなことないわよ、お味噌汁の湯気でのぼせちゃっただけ……」"

    "つねくんの手がカウンター越しに伸びてきて、私の顎をそっと指先で持ち上げた。"

    ts "「さっき玄関を開けた瞬間、キッチンの奥から声が聞こえたけど」"
    ts "「……また、一人でイってたんだろう？」"

    "見透かされた羞恥と、夫が私の淫らな秘密にこれほど強く反応している歓喜が同時に込み上げる。"

    mc "「……ごめんなさい……。だって、これ重くて……歩くだけで、どうしても勝手に感じちゃうの……」"

    "つねくんは喉の奥で低く唸ると、キッチンに立つ私の背後へと回り込み、コンロの火を止める間もなく抱きすくめた。"
    "そしてエプロンとスカートの上から、股間の中央に不自然に盛り上がっている金属の輪郭を掌で強く押し当てた。"

    scene ev kitchen_embrace with quick_dissolve
    show crimson_overlay at crimson_pulse
    with quick_dissolve

    mc "「ひぐっ……！！ あ、あぁぁっ……つねくん、だめ、ご飯の支度が……っ！！」"
    ts "「……また太くしたのか？ 服の上からでも、こんなにハッキリ形が浮き出てるじゃないか……」"

    $ play_se_safe("audio/orgasm3.mp3", channel="se2")
    "つねくんの指先が布地越しに、突き出した突起と武骨なピアスの稜線をグリグリと強く弾く。"

    mc "「んあああああっ！！ イッちゃう、またイッちゃうぅぅっ！！」"

    "私はキッチンのシンクに突っ伏したまま艶めかしい悲鳴を上げ、その場で再び激しい絶頂の波へと叩き落とされた。"
    "武男が残した過去の傷跡は、もうどこにもない。"
    "この武骨で重たい銀のピアスは、私が自らの意志で選び取り、愛する夫・常起と魂の最も深い場所で繋がり続けるために打ち込んだ――"
    "一生抜けることのない『愛の楔』なのだから。"

    $ stop_climax_audio(fadeout=1.2)
    hide crimson_overlay with slow_dissolve
    hide michiko with slow_dissolve
    hide tsuneki with slow_dissolve
    call ending_outro("ANOTHER END I「愛の楔」", ending_id="ANOTHER_1")

## =============================================================================
## ANOTHER END II：同じ秘密（原作：第34章「抱擁」ラストベース）
## =============================================================================
label michiko_ending_secret:
    scene bg room_night with slow_dissolve
    pause 0.8

    "つねくんには『智美』という大切な恋人がいる。私には、誰にも言えない過去と、このピアスの秘密がある。"
    "その背後に同じ男の影があることなど、今はまだ知る由もなかった。"
    "同じ秘密と罪を抱え、互いの壊れた部分ごと求め合ったあの日から、数週間が過ぎた。"

    pause 0.5

    "――私が見つけた『秘密』の答えは、思いがけない場所で目の前に現れることになる。"

    $ stop_bgm_safe(fadeout=1.5)
    $ play_bgm_safe("audio/window_seat.mp3", fadein=2.0)
    scene bg street_evening with dark_cut
    pause 0.8

    "土曜日、夕方のみなとみらい。買い物を終えて駅へ向かっていた私は、人混みの少し先に、見覚えのある後ろ姿を見つけた。"
    "スーツではなく私服姿のつねくん。そしてその隣を寄り添うように歩く、落ち着いた雰囲気の大人の女性。"

    show tsuneki casual at silhouette_left
    show tomomi normal at silhouette_right
    with quick_dissolve

    "（……あの方が、『智美』さん……）"

    "二人は言葉を交わしながら、駅の改札の方へゆっくりと歩いていく。"
    "女性は一瞬だけ寂しそうに伏し目がちになり、それを見たつねくんが、愛おしさと苦痛が混ざった顔で彼女の肩にそっと手を添えた。"

    "その瞬間、胸の奥が不思議と痛まなかった。"
    "問い詰めることも、今ここで声を上げることもできる。けれど、私には分かっていた。"
    "つねくんがあの女性に向けるその眼差しは、あの夜、私の秘密を見たときに見せた瞳とまったく同じ色をしているのだと。"

    hide tsuneki with slow_dissolve
    hide tomomi with slow_dissolve
    pause 0.6

    "私は二人の背中が人混みに消えるまで見送ると、何事もなかったかのように家路についた。"

    scene bg home_living with dark_cut
    pause 0.8

    "その夜。いつもより少し遅くなって玄関のドアが開いた。"

    show michiko normal at silhouette_left
    show tsuneki normal at silhouette_right
    with quick_dissolve

    ts "「ただいま。遅くなってごめん、美智子」"
    mc "「おかえりなさい、つねくん。お疲れ様」"

    "少しだけ後ろめたそうに視線を伏せる夫に、私は穏やかな微笑みで温かいお茶を差し出した。"
    "テーブルの上で湯気が揺れる。彼は知らない。私が今日、みなとみらいで二人の姿を見ていたことも――"
    "そして私が、この先の人生で一度も彼を問い詰めるつもりがないことも。"

    "『あなたにも、私にも、誰にも言えない秘密がある』"
    "お互いに隠された傷と罪を抱えているからこそ、私たちはきっと、どんなに綺麗なだけの夫婦よりも深く繋がっている。"

    "湯呑みを両手で包みながら、私は静かに微笑んだ。――これからは、私があなたの秘密をすべて見守る共犯者なのだから。"

    hide michiko with slow_dissolve
    hide tsuneki with slow_dissolve
    call ending_outro("ANOTHER END II「同じ秘密」", ending_id="ANOTHER_2")
