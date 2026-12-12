"""
『愛の形』 かまいたちの夜風ビジュアルアセット加工・生成スクリプト
- 生成済みアートワーク（.jpg）を 1280x720 PNG に統一・色調調整
- 人物シルエット（純黒背景）の外部フラッドフィル透過処理＋ソフトリムライト化
- 未生成背景（bg_title, bg_cafe）の高品位プロシージャル生成
"""

from collections import deque
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ARTIFACT_DIR = Path(
    r"C:\Users\tsune\.gemini\antigravity\brain\ff51bb4d-2b4d-4ee4-9793-661385f29395"
)
OUT_DIR = Path(__file__).resolve().parent.parent / "game" / "images"
W, H = 1280, 720
CHAR_W, CHAR_H = 600, 720


def fit_cover(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """アスペクト比を維持して target_w x target_h にセンタークロップ＆リサイズ。"""
    src_w, src_h = img.size
    scale = max(target_w / src_w, target_h / src_h)
    new_w = int(round(src_w * scale))
    new_h = int(round(src_h * scale))
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))


def extract_white_bg_silhouette(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """
    白背景のアニメ調シルエット画像から白背景と腕の隙間を綺麗に透過し、
    白フリンジ除去（デコンタミネーション）を行って tomomi_tremble と同等の質感に整える。
    """
    src_w, src_h = img.size
    scale = min(target_w / src_w, target_h / src_h)
    new_w = int(round(src_w * scale))
    new_h = int(round(src_h * scale))
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS).convert("RGB")

    canvas = Image.new("RGB", (target_w, target_h), (255, 255, 255))
    paste_x = (target_w - new_w) // 2
    paste_y = target_h - new_h
    canvas.paste(resized, (paste_x, paste_y))

    px = canvas.load()
    alpha = Image.new("L", (target_w, target_h), 0)
    apx = alpha.load()

    for y in range(target_h):
        for x in range(target_w):
            r, g, b = px[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum >= 242:
                apx[x, y] = 0
            elif lum <= 145:
                apx[x, y] = 255
                # tomomi_tremble に合わせてわずかに暗く引き締める
                px[x, y] = (int(r * 0.85), int(g * 0.85), int(b * 0.88))
            else:
                # 境界のアンチエイリアス部：白背景の混入を除いて濃紺に馴染ませる
                a = int(255 * (242 - lum) / (242 - 145))
                apx[x, y] = max(0, min(255, a))
                px[x, y] = (14, 18, 28)

    # 境界のごく微細な白フリンジを防ぐためアルファを1pxだけ馴染ませる
    rgba = canvas.convert("RGBA")
    rgba.putalpha(alpha)
    return rgba


def extract_silhouette_alpha(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """
    純黒背景に描かれたシルエット立ち絵から、外周フラッドフィルで背景のみを透過する。
    人物内部の漆黒・濃紺シルエットは不透明のまま保持し、エッジのみ滑らかにフェザー処理する。
    """
    # まず縦横比を保って target_w x target_h 内に収める（下揃え）
    src_w, src_h = img.size
    scale = min(target_w / src_w, target_h / src_h)
    new_w = int(round(src_w * scale))
    new_h = int(round(src_h * scale))
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS).convert("RGB")

    canvas = Image.new("RGB", (target_w, target_h), (0, 0, 0))
    paste_x = (target_w - new_w) // 2
    paste_y = target_h - new_h
    canvas.paste(resized, (paste_x, paste_y))

    px = canvas.load()
    # リムライトの微細な途切れを塞ぐため、非黒ピクセルをわずかに膨張させたバリアを作成
    barrier_img = Image.new("L", (target_w, target_h), 0)
    bpx = barrier_img.load()
    for y in range(target_h):
        for x in range(target_w):
            if max(px[x, y]) >= 10:
                bpx[x, y] = 255
    barrier_img = barrier_img.filter(ImageFilter.MaxFilter(7))
    bpx = barrier_img.load()

    visited = [[False] * target_w for _ in range(target_h)]
    bg_mask = [[False] * target_w for _ in range(target_h)]

    q = deque()
    for x in range(target_w):
        if bpx[x, 0] == 0:
            visited[0][x] = True
            bg_mask[0][x] = True
            q.append((x, 0))
    for y in range(int(target_h * 0.85)):
        for x in (0, target_w - 1):
            if not visited[y][x] and bpx[x, y] == 0:
                visited[y][x] = True
                bg_mask[y][x] = True
                q.append((x, y))

    # バリア（封鎖されたリムライト）に当たるまで外側のみを塗りつぶす
    while q:
        cx, cy = q.popleft()
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < target_w and 0 <= ny < target_h and not visited[ny][nx]:
                visited[ny][nx] = True
                if bpx[nx, ny] == 0:
                    bg_mask[ny][nx] = True
                    q.append((nx, ny))

    alpha = Image.new("L", (target_w, target_h), 255)
    apx = alpha.load()
    for y in range(target_h):
        for x in range(target_w):
            if bg_mask[y][x]:
                apx[x, y] = 0

    # バリアで2px分内側に残った黒縁を戻すため、2pxだけ収縮させてから軽くフェザー
    alpha = alpha.filter(ImageFilter.MinFilter(3))
    alpha = alpha.filter(ImageFilter.GaussianBlur(radius=0.8))

    rgba = canvas.convert("RGBA")
    rgba.putalpha(alpha)
    return rgba


def apply_athletic_muscular_warp(rgba: Image.Image) -> Image.Image:
    """
    takeo_golf.png と釣り合う、太すぎず細すぎない筋肉質（逆三角形）へ調整するワープ。
    """
    w, h = rgba.size
    cx = w / 2.0

    inner_scale = 0.92
    nw = int(round(w * inner_scale))
    nh = int(round(h * inner_scale))
    shrunk = rgba.resize((nw, nh), Image.Resampling.LANCZOS)
    padded = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    padded.paste(shrunk, ((w - nw) // 2, h - nh))

    src = padded.load()
    dst_img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dst = dst_img.load()

    def smoothstep(edge0, edge1, x):
        t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
        return t * t * (3.0 - 2.0 * t)

    for y in range(h):
        ny = y / h
        traps = smoothstep(0.24, 0.38, ny)
        chest_arms = smoothstep(0.36, 0.56, ny)
        waist = smoothstep(0.58, 0.85, ny)
        # 肩・胸・腕にかけて最大 1.22倍、腰にかけて 1.12倍へ自然に調整
        scale_x = 0.98 + 0.18 * traps + 0.06 * chest_arms - 0.10 * waist

        for x in range(w):
            sx = cx + (x - cx) / scale_x
            if 0 <= sx < w - 1:
                x0 = int(sx)
                fx = sx - x0
                c0 = src[x0, y]
                c1 = src[x0 + 1, y]
                dst[x, y] = (
                    int(c0[0] * (1 - fx) + c1[0] * fx),
                    int(c0[1] * (1 - fx) + c1[1] * fx),
                    int(c0[2] * (1 - fx) + c1[2] * fx),
                    int(c0[3] * (1 - fx) + c1[3] * fx),
                )
    return dst_img


def apply_gorilla_muscular_warp(rgba: Image.Image) -> Image.Image:
    """
    頭部のサイズを保ったまま、首・僧帽筋・肩幅・胸板・腕を大幅に拡張し、
    圧倒的な筋肉質のゴリラ体型へ変形する（逆写像＋バイリニア補間）。
    """
    w, h = rgba.size
    cx = w / 2.0

    # 見切れを防ぐため、まず人物をわずかに縮小して中央下揃えに再配置する
    inner_scale = 0.86
    nw = int(round(w * inner_scale))
    nh = int(round(h * inner_scale))
    shrunk = rgba.resize((nw, nh), Image.Resampling.LANCZOS)
    padded = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    padded.paste(shrunk, ((w - nw) // 2, h - nh))

    src = padded.load()
    dst_img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dst = dst_img.load()

    def smoothstep(edge0, edge1, x):
        t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
        return t * t * (3.0 - 2.0 * t)

    for y in range(h):
        ny = y / h
        # 頭部は小さく維持(0.95)、僧帽筋〜肩〜胸板〜腕にかけて1.45倍まで拡張、腰は1.28倍
        traps = smoothstep(0.24, 0.38, ny)
        chest_arms = smoothstep(0.36, 0.56, ny)
        waist = smoothstep(0.58, 0.85, ny)
        scale_x = 0.96 + 0.36 * traps + 0.14 * chest_arms - 0.16 * waist

        for x in range(w):
            sx = cx + (x - cx) / scale_x
            if 0 <= sx < w - 1:
                x0 = int(sx)
                fx = sx - x0
                c0 = src[x0, y]
                c1 = src[x0 + 1, y]
                dst[x, y] = (
                    int(c0[0] * (1 - fx) + c1[0] * fx),
                    int(c0[1] * (1 - fx) + c1[1] * fx),
                    int(c0[2] * (1 - fx) + c1[2] * fx),
                    int(c0[3] * (1 - fx) + c1[3] * fx),
                )
    return dst_img


def apply_plump_warp(rgba: Image.Image) -> Image.Image:
    """
    頭部の縦横比を保ちつつ、肩・胸・胴・腰回りに自然な丸みとふくよかさ（55歳女性体型）を
    与える水平プロファイル変形（逆写像＋バイリニア補間）。
    """
    w, h = rgba.size
    cx = w / 2.0
    src = rgba.load()
    dst_img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dst = dst_img.load()

    def smoothstep(edge0, edge1, x):
        t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
        return t * t * (3.0 - 2.0 * t)

    for y in range(h):
        ny = y / h
        # 頭部はほぼ維持(1.03)、肩〜胸〜腰にかけて滑らかに1.26〜1.30倍へ
        s1 = smoothstep(0.24, 0.42, ny)
        s2 = smoothstep(0.42, 0.78, ny)
        scale_x = 1.03 + 0.21 * s1 + 0.05 * s2

        for x in range(w):
            sx = cx + (x - cx) / scale_x
            if 0 <= sx < w - 1:
                x0 = int(sx)
                fx = sx - x0
                c0 = src[x0, y]
                c1 = src[x0 + 1, y]
                dst[x, y] = (
                    int(c0[0] * (1 - fx) + c1[0] * fx),
                    int(c0[1] * (1 - fx) + c1[1] * fx),
                    int(c0[2] * (1 - fx) + c1[2] * fx),
                    int(c0[3] * (1 - fx) + c1[3] * fx),
                )
    return dst_img


def generate_tsuneki_silhouette() -> Image.Image:
    """
    常起（短髪の53歳男性）の『かまいたちの夜』風シルエット立ち絵を生成する。
    武男よりやや細身〜標準体型、穏やかで少し疲れた肩のライン、整った短髪、青白いリムライト。
    """
    w, h = CHAR_W, CHAR_H
    cx = w // 2
    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rim = Image.new("RGBA", (w, h), (0, 0, 0, 0))

    # 人物のシルエット形状（短髪・53歳男性・シャツ＋ジャケット）
    body_poly = [
        (cx - 26, 212),
        (cx + 26, 212),
        (cx + 36, 250),
        (cx + 128, 286),
        (cx + 150, 440),
        (cx + 142, h),
        (cx - 142, h),
        (cx - 150, 440),
        (cx - 128, 286),
        (cx - 36, 250),
    ]
    bd = ImageDraw.Draw(base)
    bd.polygon(body_poly, fill=(6, 9, 18, 245))
    # 頭部（短髪・少し角ばった大人の輪郭）
    bd.ellipse([cx - 46, 96, cx + 46, 216], fill=(6, 9, 18, 248))
    # 短髪の生え際・トップの自然なシルエット
    bd.polygon(
        [
            (cx - 48, 148),
            (cx - 50, 114),
            (cx - 28, 92),
            (cx + 4, 88),
            (cx + 36, 96),
            (cx + 50, 118),
            (cx + 46, 152),
        ],
        fill=(6, 9, 18, 250),
    )

    # 青白い逆光リムライト
    rd = ImageDraw.Draw(rim)
    rim_col = (145, 180, 230, 175)
    rd.arc([cx - 48, 90, cx + 48, 214], start=185, end=-5, fill=rim_col, width=3)
    rd.line([(cx - 45, 148), (cx - 34, 194), (cx - 12, 216)], fill=(120, 155, 210, 140), width=2)
    rd.line([(cx + 45, 148), (cx + 34, 194), (cx + 12, 216)], fill=(120, 155, 210, 140), width=2)
    rd.line([(cx - 36, 250), (cx - 128, 286), (cx - 148, 440), (cx - 140, h)], fill=rim_col, width=3)
    rd.line([(cx + 36, 250), (cx + 128, 286), (cx + 148, 440), (cx + 140, h)], fill=rim_col, width=3)
    # 襟元のライン
    rd.line([(cx - 32, 252), (cx, 358), (cx + 32, 252)], fill=(110, 140, 190, 120), width=2)

    rim_glow = rim.filter(ImageFilter.GaussianBlur(radius=4.5))
    out = Image.alpha_composite(base, rim_glow)
    out = Image.alpha_composite(out, rim)
    return out


def slim_center_figure(img: Image.Image) -> Image.Image:
    """
    ev_parting_back.png 用：背景の建物・電柱を一切動かさず、
    中央（x=640付近）の人物の肩〜腰の横幅だけを約12%ほど自然に細くする局所ワープ。
    """
    w, h = img.size
    cx = w * 0.50
    src = img.load()
    out = img.copy()
    dst = out.load()

    def smoothstep(e0, e1, v):
        t = max(0.0, min(1.0, (v - e0) / (e1 - e0)))
        return t * t * (3.0 - 2.0 * t)

    for y in range(h):
        # 頭(y<240)と足元(y>620)はほぼ維持し、肩〜腰〜太もも(y=290..540)に効かせる
        vy = smoothstep(235, 310, y) * (1.0 - smoothstep(530, 620, y))
        if vy <= 0.0:
            continue
        k = 0.13 * vy  # 中心部の縮小率（約13%細く）

        for x in range(w):
            dx = x - cx
            adx = abs(dx)
            if adx >= 170.0:
                continue
            # adx in [0, 170]: 中心を縮めた分、外側(85..170のアスファルト)で滑らかに補償
            # 逆写像: 中心付近では src_dx = dx / (1 - k)、端170で src_dx = dx
            w_rad = 1.0 - smoothstep(65.0, 170.0, adx)
            sx = cx + dx / (1.0 - k * w_rad)
            if 0 <= sx < w - 1:
                x0 = int(sx)
                fx = sx - x0
                c0 = src[x0, y]
                c1 = src[x0 + 1, y]
                dst[x, y] = (
                    int(c0[0] * (1 - fx) + c1[0] * fx),
                    int(c0[1] * (1 - fx) + c1[1] * fx),
                    int(c0[2] * (1 - fx) + c1[2] * fx),
                )
    return out


def create_vignette_overlay(w: int, h: int, strength: int = 135) -> Image.Image:
    vig = Image.new("L", (w, h), 0)
    cx, cy = w / 2, h / 2
    max_d = math.hypot(cx, cy)
    p = vig.load()
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            d = math.hypot(x - cx, y - cy) / max_d
            val = int(min(255, max(0, (d ** 1.8) * strength)))
            p[x, y] = val
            if x + 1 < w:
                p[x + 1, y] = val
            if y + 1 < h:
                p[x, y + 1] = val
            if x + 1 < w and y + 1 < h:
                p[x + 1, y + 1] = val
    overlay = Image.new("RGBA", (w, h), (3, 5, 12, 255))
    overlay.putalpha(vig)
    return overlay


def generate_bg_title() -> Image.Image:
    """
    深い紺・藍・漆黒のタイトル背景：
    夜窓からの月光と斜光、揺れるカーテンの柔らかいボケ影を多層合成する。
    """
    base = Image.new("RGBA", (W, H), (5, 8, 18, 255))
    draw = ImageDraw.Draw(base)
    # 深い藍の縦グラデーション
    for y in range(H):
        t = y / H
        r = int(5 + 8 * (1 - t))
        g = int(8 + 16 * (1 - t))
        b = int(18 + 34 * (1 - t))
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # 右側の窓から差し込む淡い月明かりの斜光
    light = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(light)
    ld.polygon(
        [(820, 40), (1180, 40), (960, 720), (340, 720)],
        fill=(70, 105, 165, 52),
    )
    ld.polygon(
        [(900, 60), (1120, 60), (920, 720), (540, 720)],
        fill=(120, 160, 215, 36),
    )
    # 窓枠のシルエット
    ld.rectangle([820, 40, 1180, 520], outline=(135, 175, 230, 65), width=4)
    ld.line([(1000, 40), (1000, 520)], fill=(10, 14, 28, 220), width=10)
    ld.line([(820, 270), (1180, 270)], fill=(10, 14, 28, 220), width=8)
    light = light.filter(ImageFilter.GaussianBlur(radius=22))
    base = Image.alpha_composite(base, light)

    # カーテンの柔らかなドレープ影
    curtain = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(curtain)
    for i, x in enumerate(range(770, 920, 24)):
        alpha = 110 - i * 10
        cd.polygon([(x, 0), (x + 14, 0), (x + 2, 720), (x - 16, 720)], fill=(4, 6, 14, max(20, alpha)))
    curtain = curtain.filter(ImageFilter.GaussianBlur(radius=8))
    base = Image.alpha_composite(base, curtain)

    # 周辺減光
    base = Image.alpha_composite(base, create_vignette_overlay(W, H, 155))
    return base.convert("RGB")


def generate_bg_cafe() -> Image.Image:
    """
    午後のカフェ背景（深いスレートブルー・藍・チャコール、ブラインドの斜光とテーブル）。
    """
    base = Image.new("RGBA", (W, H), (10, 14, 26, 255))
    draw = ImageDraw.Draw(base)
    for y in range(H):
        t = y / H
        r = int(16 - 8 * t)
        g = int(22 - 12 * t)
        b = int(38 - 18 * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # 窓枠とブラインド越しの柔らかい斜光ビーム
    beams = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beams)
    bd.rectangle([90, 50, 540, 470], fill=(45, 68, 108, 90))
    for sy in range(70, 460, 32):
        # ブラインドの隙間からの光条
        bd.polygon(
            [(95, sy), (535, sy), (880, sy + 240), (380, sy + 240)],
            fill=(115, 148, 198, 24),
        )
        bd.rectangle([90, sy + 14, 540, sy + 22], fill=(8, 11, 20, 180))
    beams = beams.filter(ImageFilter.GaussianBlur(radius=10))
    base = Image.alpha_composite(base, beams)

    # 奥の店内シルエット（ぼかしたテーブル・ペンダントライト）
    depth = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(depth)
    dd.ellipse([910, 140, 970, 185], fill=(175, 165, 145, 70))
    dd.line([(940, 0), (940, 140)], fill=(12, 14, 22, 200), width=4)
    depth = depth.filter(ImageFilter.GaussianBlur(radius=14))
    base = Image.alpha_composite(base, depth)

    # 手前の木製テーブルと2つのカップの影
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    fd.polygon([(0, 515), (1280, 515), (1280, 720), (0, 720)], fill=(8, 10, 18, 245))
    fd.line([(0, 515), (1280, 515)], fill=(80, 102, 138, 110), width=2)
    # カップ2つ（左右）
    for cx in (430, 840):
        fd.ellipse([cx - 46, 505, cx + 46, 528], fill=(18, 22, 34, 230), outline=(95, 120, 160, 110))
        fd.polygon([(cx - 32, 468), (cx + 32, 468), (cx + 22, 512), (cx - 22, 512)], fill=(12, 15, 25, 245))
        fd.arc([cx - 32, 462, cx + 32, 474], 0, 360, fill=(130, 160, 200, 120), width=2)
    fg = fg.filter(ImageFilter.GaussianBlur(radius=1.2))
    base = Image.alpha_composite(base, fg)

    base = Image.alpha_composite(base, create_vignette_overlay(W, H, 140))
    return base.convert("RGB")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    bg_map = {
        "bg_hotel_exterior.png": "bg_hotel_exterior_1796139541521.jpg",
        "bg_hotel_room.png": "bg_hotel_room_1796139541985.jpg",
        "bg_mansion_distant.png": "bg_mansion_distant_1796139542887.jpg",
        "bg_street_evening.png": "bg_street_evening_1796139547474.jpg",
        "bg_room_night.png": "bg_room_night_1796139558569.jpg",
        "bg_mansion_door.png": "luxury_apartment_corridor_night_1796183408606.jpg",
        "bg_takeo_bedroom.png": "luxury_bedroom_night_bg_1796183409268.jpg",
        "bg_office_morning.png": "office_morning_bg_1796183411383.jpg",
        "bg_golf_course.png": "golf_course_fairway_twilight_1796207290563.jpg",
        "bg_bar_night.png": "japanese_bar_counter_night_1796207292770.jpg",
        "bg_takeo_living.png": "luxury_apartment_living_room_night_1796207293191.jpg",
        "bg_bathroom_night.png": "jp_bathroom_kamaitachi_night_1796207295228.jpg",
        "bg_train_evening.png": "japanese_commuter_train_night_bg_1796228611446.jpg",
        "bg_taxi_dawn.png": "taxi_dawn_bg_1796228645918.jpg",
        "bg_hotel_minatomirai.png": "yokohama_hotel_night_bg_1796304460216.jpg",
        "bg_clinic_room.png": "aesthetic_treatment_room_night_1796358802798.jpg",
        "bg_washroom_mirror.png": "washroom_night_bg_1796358805351.jpg",
        "ev_cafe_phone.png": "ev_cafe_phone_1796139562598.jpg",
        "ev_bed_embrace.png": "hotel_embrace_silhouette_v2_1796319556956.jpg",
        "ev_bed_takeo.png": "kamaitachi_bedroom_scene_1796319638871.jpg",
        "ev_parting_back.png": "kamaitachi_night_street_woman_walking_away_1796228069301.jpg",
        "ev_smartphone_dark.png": "kamaitachi_bedroom_smartphone_event_1796228701362.jpg",
        "ev_tomomi_reveal.png": "kamaitachi_hotel_silhouette_v2_1796319477278.jpg",
    }

    for out_name, src_name in bg_map.items():
        src_path = ARTIFACT_DIR / src_name
        img = Image.open(src_path).convert("RGB")
        fitted = fit_cover(img, W, H)
        if out_name == "ev_parting_back.png":
            fitted = slim_center_figure(fitted)
        # わずかに周辺減光を足して画面全体のトーンを統一
        comp = Image.alpha_composite(fitted.convert("RGBA"), create_vignette_overlay(W, H, 90))
        comp.convert("RGB").save(OUT_DIR / out_name)
        print(f"Processed background/event: {out_name}")

    char_map = {
        "tomomi_normal.png": "mature_woman_silhouette_v1_1796319877029.jpg",
        "tomomi_distant.png": "mature_woman_silhouette_sad_1796183390238.jpg",
        "tomomi_tremble.png": "kamaitachi_woman_silhouette_black_1796183414451.jpg",
        "tsuneki_normal.png": "silhouette_japanese_man_53_final_1796183427110.jpg",
        "takeo_shadow.png": "silhouette_mature_man_1796185747947.jpg",
        "takeo_golf.png": "golfer_man_silhouette_1796227897031.jpg",
    }

    for out_name, src_name in char_map.items():
        src_path = ARTIFACT_DIR / src_name
        img = Image.open(src_path)
        if out_name == "tomomi_normal.png":
            cutout = extract_white_bg_silhouette(img, CHAR_W, CHAR_H)
        else:
            cutout = extract_silhouette_alpha(img, CHAR_W, CHAR_H)
        if out_name == "takeo_shadow.png":
            cutout = apply_athletic_muscular_warp(cutout)
        if out_name == "takeo_golf.png":
            # 顔の内側（目・鼻・口）の微細なハイライトを抑えて完全な影絵シルエットにする
            eroded = cutout.getchannel("A").filter(ImageFilter.MinFilter(13))
            epx = eroded.load()
            cpx = cutout.load()
            for y in range(int(CHAR_H * 0.08), int(CHAR_H * 0.30)):
                for x in range(int(CHAR_W * 0.36), int(CHAR_W * 0.64)):
                    if epx[x, y] == 255:
                        r, g, b, a = cpx[x, y]
                        cpx[x, y] = (min(r, 6), min(g, 9), min(b, 18), a)
        cutout.save(OUT_DIR / out_name)
        print(f"Processed silhouette cutout: {out_name}")

    generate_bg_title().save(OUT_DIR / "bg_title.png")
    print("Generated procedural: bg_title.png")
    generate_bg_cafe().save(OUT_DIR / "bg_cafe.png")
    print("Generated procedural: bg_cafe.png")


if __name__ == "__main__":
    main()
