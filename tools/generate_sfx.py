"""
『愛の形』 効果音（SE）プロシージャル生成スクリプト
16-bit PCM WAV (44100Hz) を game/audio/ に出力する。
"""

import math
import random
import struct
import wave
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "game" / "audio"
SR = 44100


def save_wav(filename: str, samples: list[float], normalize: float = 0.88):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    peak = max((abs(s) for s in samples), default=1.0)
    scale = normalize / peak if peak > 1e-6 else 1.0
    pcm = bytearray()
    for s in samples:
        val = max(-1.0, min(1.0, s * scale))
        pcm.extend(struct.pack("<h", int(val * 32767)))

    path = OUT_DIR / filename
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm)
    print(f"Generated SFX: {path.name} ({len(samples) / SR:.2f}s)")


def lowpass(samples: list[float], cutoff_hz: float) -> list[float]:
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / SR
    alpha = dt / (rc + dt)
    out = [0.0] * len(samples)
    prev = 0.0
    for i, x in enumerate(samples):
        prev = prev + alpha * (x - prev)
        out[i] = prev
    return out


def highpass(samples: list[float], cutoff_hz: float) -> list[float]:
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / SR
    alpha = rc / (rc + dt)
    out = [0.0] * len(samples)
    prev_y = 0.0
    prev_x = 0.0
    for i, x in enumerate(samples):
        y = alpha * (prev_y + x - prev_x)
        out[i] = y
        prev_y = y
        prev_x = x
    return out


def gen_heartbeat() -> list[float]:
    """重い鼓動（ドクン…ドクン…の1セット、約1.5秒）。"""
    dur = 1.5
    n = int(SR * dur)
    buf = [0.0] * n
    rng = random.Random(42)

    def add_thump(start_s: float, f_start: float, f_end: float, length_s: float, amp: float):
        s0 = int(start_s * SR)
        m = int(length_s * SR)
        phase = 0.0
        for i in range(m):
            if s0 + i >= n:
                break
            t = i / SR
            env = math.sin(math.pi * min(1.0, t / 0.025)) if t < 0.025 else math.exp(-t * 14.0)
            freq = f_end + (f_start - f_end) * math.exp(-t * 18.0)
            phase += 2.0 * math.pi * freq / SR
            thump = math.sin(phase) + 0.35 * math.sin(phase * 2.0)
            body_noise = (rng.random() * 2.0 - 1.0) * 0.25 * math.exp(-t * 24.0)
            buf[s0 + i] += (thump + body_noise) * env * amp

    # 1拍目・2拍目の1セットのみ
    add_thump(0.05, 82.0, 38.0, 0.28, 1.0)
    add_thump(0.25, 68.0, 34.0, 0.24, 0.72)

    return lowpass(buf, 190.0)


def gen_phone_vibe() -> list[float]:
    """テーブルの上で震えるスマホのバイブ音（ブブッ…ブブッ）。"""
    dur = 1.15
    n = int(SR * dur)
    buf = [0.0] * n
    rng = random.Random(7)

    for start_s, length_s in [(0.05, 0.28), (0.48, 0.32)]:
        s0 = int(start_s * SR)
        m = int(length_s * SR)
        for i in range(m):
            if s0 + i >= n:
                break
            t = i / SR
            attack = min(1.0, t / 0.015)
            release = min(1.0, (length_s - t) / 0.025)
            env = attack * release
            vib = (
                0.7 * math.sin(2.0 * math.pi * 142.0 * t)
                + 0.4 * math.sin(2.0 * math.pi * 284.0 * t)
                + 0.2 * (rng.random() * 2.0 - 1.0)
            )
            buf[s0 + i] += vib * env

    return lowpass(buf, 900.0)


def gen_door_open() -> list[float]:
    """ラッチが外れて重いドアが開く音（ガチャッ…ギィ…）。"""
    dur = 1.05
    n = int(SR * dur)
    buf = [0.0] * n
    rng = random.Random(101)

    # ラッチの金属クリック（2段階）
    for c_time, c_freq, c_amp in [(0.04, 1800.0, 0.8), (0.11, 2400.0, 1.0)]:
        s0 = int(c_time * SR)
        for i in range(int(0.05 * SR)):
            if s0 + i >= n:
                break
            t = i / SR
            env = math.exp(-t * 95.0)
            sig = math.sin(2.0 * math.pi * c_freq * t) + 0.6 * (rng.random() * 2.0 - 1.0)
            buf[s0 + i] += sig * env * c_amp

    # 重いドアが開く低い空気音＋微かな蝶番の軋み
    creak_phase = 0.0
    for i in range(int(0.18 * SR), int(0.95 * SR)):
        t = (i - int(0.18 * SR)) / SR
        env = math.sin(math.pi * min(1.0, t / 0.77))
        creak_f = 185.0 + 35.0 * math.sin(2.0 * math.pi * 3.2 * t)
        creak_phase += 2.0 * math.pi * creak_f / SR
        creak = 0.14 * math.sin(creak_phase) * (0.5 + 0.5 * math.sin(2.0 * math.pi * 28.0 * t))
        air = 0.22 * (rng.random() * 2.0 - 1.0)
        buf[i] += (creak + air) * env

    return lowpass(buf, 3200.0)


def gen_door_close() -> list[float]:
    """重いドアが閉まり、ロックが掛かる音。"""
    dur = 0.75
    n = int(SR * dur)
    buf = [0.0] * n
    rng = random.Random(202)

    # ドア枠に当たる重い低音
    s0 = int(0.06 * SR)
    for i in range(int(0.28 * SR)):
        if s0 + i >= n:
            break
        t = i / SR
        env = math.exp(-t * 22.0)
        thud = math.sin(2.0 * math.pi * (95.0 * math.exp(-t * 10.0) + 42.0) * t)
        noise = (rng.random() * 2.0 - 1.0) * math.exp(-t * 40.0)
        buf[s0 + i] += (thud * 0.9 + noise * 0.5) * env

    # ラッチの噛み合い
    s1 = int(0.16 * SR)
    for i in range(int(0.04 * SR)):
        if s1 + i >= n:
            break
        t = i / SR
        buf[s1 + i] += (math.sin(2.0 * math.pi * 2100.0 * t) + 0.5 * (rng.random() * 2.0 - 1.0)) * math.exp(-t * 110.0) * 0.6

    return lowpass(buf, 2600.0)


def gen_footsteps() -> list[float]:
    """夜の静かな通り／廊下を歩く足音（4歩）。"""
    dur = 2.3
    n = int(SR * dur)
    buf = [0.0] * n
    rng = random.Random(303)

    steps = [0.12, 0.66, 1.20, 1.74]
    for idx, st in enumerate(steps):
        s0 = int(st * SR)
        # ヒール・革靴の乾いた接地音＋微かな余韻
        f_base = 110.0 + (idx % 2) * 14.0
        for i in range(int(0.16 * SR)):
            if s0 + i >= n:
                break
            t = i / SR
            env = math.exp(-t * 38.0)
            tap = math.sin(2.0 * math.pi * f_base * t) * 0.6 + (rng.random() * 2.0 - 1.0) * math.exp(-t * 55.0) * 0.8
            buf[s0 + i] += tap * env

    return lowpass(buf, 2200.0)


def gen_wet_squelch() -> list[float]:
    """
    咀嚼音や水をかき回すような、粘性と湿り気のあるピチャピチャ／クチャクチャ音（約1.8秒）。
    サイン波の電子音感を抑え、帯域制限ノイズの湿潤な擦れと低い吸着・剥離パルスで合成する。
    """
    dur = 1.8
    n = int(SR * dur)
    buf = [0.0] * n
    rng = random.Random(606)

    # 1) 水をかき回すような連続的な湿潤ベース（帯域制限ノイズ＋ゆっくりした揺らぎ）
    raw_base = [rng.random() * 2.0 - 1.0 for _ in range(n)]
    stir_noise = highpass(lowpass(raw_base, 1400.0), 320.0)
    for i in range(n):
        t = i / SR
        fade = math.sin(math.pi * (t / dur)) ** 0.7
        # 4Hz前後のかき回し変調
        mod = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(2.0 * math.pi * 3.6 * t + 0.8 * math.sin(2.0 * math.pi * 1.4 * t)))
        buf[i] += stir_noise[i] * fade * mod * 0.45

    # 2) 咀嚼音・粘膜が離れるような「クチャッ」「ピチャッ」という短い湿った塊
    clusters = [0.12, 0.46, 0.84, 1.22, 1.52]
    for c_time in clusters:
        c0 = int(c_time * SR)
        # 柔らかいノイズ塊（45〜85ms）
        c_len = int(rng.uniform(0.045, 0.085) * SR)
        chunk = [rng.random() * 2.0 - 1.0 for _ in range(c_len)]
        # ピーク周波数を少しランダムに変えて「クチャ」「ピチャ」のニュアンスを出す
        hi = rng.uniform(1100.0, 2200.0)
        lo = rng.uniform(280.0, 520.0)
        filtered = highpass(lowpass(chunk, hi), lo)
        for j, val in enumerate(filtered):
            if c0 + j >= n:
                break
            u = j / c_len
            env = math.sin(math.pi * u) ** 1.2
            buf[c0 + j] += val * env * 1.15

        # ごく短い低めの吸着・剥離音（8〜15ms、サイン波感を抑えた減衰）
        for _ in range(rng.randint(2, 4)):
            p_off = rng.uniform(0.0, 0.06)
            p_s = c0 + int(p_off * SR)
            p_len = int(rng.uniform(0.008, 0.015) * SR)
            f0 = rng.uniform(260.0, 520.0)
            f1 = f0 * rng.uniform(0.55, 0.85)
            phase = 0.0
            for j in range(p_len):
                if p_s + j >= n:
                    break
                u = j / p_len
                env = math.sin(math.pi * u) * math.exp(-u * 2.5)
                freq = f0 + (f1 - f0) * u
                phase += 2.0 * math.pi * freq / SR
                buf[p_s + j] += math.sin(phase) * env * 0.22

    return lowpass(buf, 2200.0)


def gen_tension_riser() -> list[float]:
    """緊張・暗い興奮がじわじわ高まる低音ドローン（約3.2秒）。"""
    dur = 3.2
    n = int(SR * dur)
    buf = [0.0] * n
    rng = random.Random(707)

    for i in range(n):
        t = i / SR
        env = math.sin(math.pi * (t / dur)) ** 0.8
        # 55Hz と 57.5Hz のわずかなうなり
        drone = 0.55 * math.sin(2.0 * math.pi * 55.0 * t) + 0.45 * math.sin(2.0 * math.pi * 57.5 * t)
        breath = 0.12 * (rng.random() * 2.0 - 1.0)
        buf[i] = (drone + breath) * env

    return lowpass(buf, 420.0)


def main():
    save_wav("heartbeat.wav", gen_heartbeat(), normalize=0.90)
    save_wav("phone_vibe.wav", gen_phone_vibe(), normalize=0.82)
    save_wav("door_open.wav", gen_door_open(), normalize=0.85)
    save_wav("door_close.wav", gen_door_close(), normalize=0.88)
    save_wav("footsteps.wav", gen_footsteps(), normalize=0.80)
    save_wav("wet_squelch.wav", gen_wet_squelch(), normalize=0.85)
    save_wav("tension_riser.wav", gen_tension_riser(), normalize=0.72)


if __name__ == "__main__":
    main()
