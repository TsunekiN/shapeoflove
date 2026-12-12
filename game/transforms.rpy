## 『愛の形』 かまいたちの夜風 シルエット・ライティング演出 (transforms.rpy)

## =============================================================================
## キャラクターシルエット配置（青い逆光に浮かぶ硬質な影）
## =============================================================================
transform silhouette_center:
    xalign 0.5
    yalign 1.0
    alpha 0.0
    linear 0.75 alpha 1.0

transform silhouette_left:
    xalign 0.28
    yalign 1.0
    alpha 0.0
    linear 0.75 alpha 1.0

transform silhouette_right:
    xalign 0.72
    yalign 1.0
    alpha 0.0
    linear 0.75 alpha 1.0

## ゆっくりと薄れ、夜や暗がりへ溶けていく消滅
transform silhouette_fadeout:
    linear 0.9 alpha 0.0

## 心ここにあらず：意識が遠のくようにわずかに後退
transform silhouette_distant:
    linear 1.6 zoom 0.96 alpha 1.0

## 緊迫した歩み寄り（距離が詰まる・視線が迫る）
transform silhouette_closer:
    easein 1.2 zoom 1.06 alpha 1.0

## =============================================================================
## 心理・生理反応（微振動・心音・フラッシュ）
## =============================================================================
## 言葉に詰まる・微かな動揺
transform tremble_subtle:
    linear 0.05 xoffset -2
    linear 0.05 xoffset 2
    linear 0.05 xoffset -1
    linear 0.05 xoffset 1
    linear 0.05 xoffset 0

## 心臓が跳ねるような強い動揺
transform shock_shake:
    linear 0.04 xoffset -7 yoffset 3
    linear 0.04 xoffset 7 yoffset -3
    linear 0.04 xoffset -4 yoffset 2
    linear 0.04 xoffset 4 yoffset -2
    linear 0.04 xoffset 0 yoffset 0

## 心音に合わせた微かな脈動（暗い興奮・背徳感の立ち上がり）
transform heartbeat_pulse:
    xalign 0.5
    yalign 0.5
    block:
        ease 0.14 zoom 1.008
        ease 0.20 zoom 1.000
        pause 0.14
        ease 0.16 zoom 1.005
        ease 0.28 zoom 1.000
        pause 0.90
        repeat

## =============================================================================
## 背景・空間ライティング演出
## =============================================================================
## 圧迫感のある緩やかなズーム（密室・夜の静寂）
transform bg_oppressive_zoom:
    xalign 0.5
    yalign 0.5
    zoom 1.0
    linear 16.0 zoom 1.06

## 視線の移動（窓の外から手元へ／ゆっくりパン）
transform bg_slow_pan_down:
    xalign 0.5
    yalign 0.0
    zoom 1.06
    linear 8.0 yalign 0.6

## 深藍〜漆黒の暗闇がゆっくり迫る（孤独・疑念の滲み）
transform indigo_vignette_pulse:
    alpha 0.0
    block:
        ease 2.0 alpha 0.35
        ease 2.2 alpha 0.15
        repeat

## 深紅の微光（背徳・取り返しのつかない熱の予兆）
transform crimson_pulse:
    alpha 0.0
    block:
        ease 1.6 alpha 0.22
        ease 2.0 alpha 0.08
        repeat

## 瞬間的な暗転（記憶や違和感が脳裏を過る瞬間）
transform dark_blink:
    alpha 0.0
    linear 0.10 alpha 0.85
    pause 0.18
    linear 0.40 alpha 0.0

## =============================================================================
## トランジションショートカット
## =============================================================================
define slow_dissolve = Dissolve(1.4)
define quick_dissolve = Dissolve(0.28)
define dark_cut = Fade(0.5, 0.7, 0.7, color="#030408")
define cold_flash = Fade(0.08, 0.04, 0.45, color="#162238")
define crimson_flash = Fade(0.10, 0.06, 0.45, color="#2e0610")
