"""MD158 콜드 런치 (원리 과학, 픽셀 v3 화풍, 34초) → out/MD158/MD158.mp4 + contact.png
사용: python mil/px_md158.py [--preview 초 초 …]   (3D 층은 mil/assets_px_cold.py → px3/MD158: yard·hot·brk1~8·cold·sub·fly, 이름 끝 F = 불빛만 켠 층)
흐름: 0초 밤 발사장, 미사일이 불 없이 솟아 공중에서 점화(땅·차량이 물듦) → 발사관 입구로 줌인 = 핫 런치 단면(함정 갑판 아래, 배기 통로) → 2,700℃ 넘게
→ 관·갑판이 달아오름 → 고장 나면 관이 부풀어 망가짐 → 콜드 런치 단면(가스가 밀어 올림 ▶ 관 밖 점화) → 잠수함(물 밖 점화) → 구름 위 대형 미사일 → 대비 카드, 첫 장면으로.
사실: 대본 sources(미국 특허 US7398721, 위키백과 VLS·수직발사장치·Trident II·S-300). 특정 무기·부대가 아닌 개략 그림. 글자는 모두 px.overlay 고정층."""
import json, math, os, sys
from functools import lru_cache
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw
import px, px_look as L, px_vote as V
from px import W, H, INK, CREAM, GOLD, STEEL, FB11, FB22, text, big, sign, tag, leader, chip, seg, in_out, out_cubic, in_cubic, out_back, step, clamp, overlay
from px_look import K, E, O, S, XS, YS, BT, SEA, put, title
px.SAFE = True
FPS, T, OUT, D = 30, 36.9, "out/MD158", "px3/MD158"
POP, IGN, B0, IGN2, LEAVE, FAIL, BULGE, C0, GEN, EXIT, IGN3, D0, SUBP, IGN4, E0, F0 = .35, 1.55, 5.2, 6.0, 11.0, 14.0, 14.9, 17.0, 17.5, 20.5, 21.7, 24.0, 24.3, 25.9, 27.0, 30.0
RED = (px.INK, L.RED, CREAM[2])
GAS, HOT = (K[1], K[2], S[1], CREAM[1]), (K[1], K[2], K[3], K[4])
anc = lru_cache(None)(lambda n: json.load(open(f"{D}/{n}_anchors.json")))

# ---------------- 고정 층 ----------------
@lru_cache(None)
def day(n, hz=None): return L.toon3(D, n + "F", hz=hz, grime=.05)
@lru_cache(None)
def dark(n, hz=None): t, cls, _ = L.toon3(D, n, hz=hz); return L.night(t), cls
@lru_cache(None)
def spr(n): return dark(n)[0]
@lru_cache(12)
def sky(hz, dr, tw, moon, seed=3): return L.night_sky(hz, seed, dr, moon, t=tw)
def sky_t(t, hz, moon, seed=3, v=4): return sky(hz, int(t * v), int(t * 5) / 5, moon, seed).copy()
@lru_cache(4)
def hills(hz, dr, tw, moon): return L.ridge(L.ridge(sky(hz, dr, tw, moon), hz, 46, 5, (K[0], K[0], K[1])), hz, 20, 11, (INK, K[0], K[1]), 40, 40)
def flick(t, a=.16): return 1 + a * math.sin(t * 41) + a * .7 * math.sin(t * 67 + 1)
def paste(im, s, dx=0, dy=0, keep=None):
    """스프라이트를 옮겨 얹기. keep=그려도 되는 자리(발사관 앞벽에 가리게)"""
    c = Image.new("RGBA", (W, H)); c.paste(s, (int(round(dx)), int(round(dy)))); m = np.asarray(c)[..., 3] > 0
    if keep is not None: m &= keep
    return put(im, np.asarray(c)[..., :3], m), m
def clip(im, im2, mask): return put(im, np.asarray(im2), mask)
def meadow(im, t, y0, seed=3, dx=0.0, glow=0.0, gx=260):
    g = L.meadow(im, t, y0, seed, dx); m = (np.asarray(g) != np.asarray(im)).any(-1); out = put(im, np.asarray(L.night(g)), m)
    return L.light_splash(out, m, gx, y0 - 30, 170, K[3], K[4], .5 * glow) if glow > 0 else out
def plume(im, x, y, t, k=1.0, r=15, ln=70):
    """꼬리에서 아래로 뿜는 불꽃(밝은 심지 + 뜯긴 겉불)"""
    f = flick(t); im = L.fire(im, [(x, y + ln * .42 * k, r * f, ln * .62 * k, 0), (x, y + ln * .85 * k, r * .72, ln * .5 * k * f, 0)], 3, 10, t=-t * 4)
    return L.fire(im, [(x, y + ln * .18 * k, r * .62, ln * .34 * k, 0)], 8, 8, t=-t * 4, rag=.25)

# ---------------- A) 밤 발사장 (0~5.2초, 30~34초) ----------------
HZ_A = anc("yard")["hz"][1]; MO = anc("yard")["mouth"]; MA = anc("yardm")["tail"]; MOON = (328, 246, 13)
@lru_cache(None)
def tube_keep(n, hz, mouth):
    t, cls = dark(n, hz); return ~((np.asarray(t)[..., 3] > 0) & (YS > mouth[1] - 2) & (np.abs(XS - mouth[0]) < 40))
def rise_a(t):
    """꼬리의 화면 높이(발사관 입구 기준, 위가 +)"""
    a, b = t - POP, t - IGN
    if a < 0: return -122
    if b < 0: return -122 + 148 * out_cubic(clamp(a / 1.05)) ** .9 - 3 * seg(a, 1.0, 1.2)
    return 23 + 14 * b + 92 * b * b
def scene_a(t):
    ts = step(t, 15); a, b = (t - POP, t - IGN) if t < 6 else (-1, -1); q0 = t if t < 6 else t - T; im = hills(HZ_A, int(q0 * 4), int(q0 * 5) / 5, MOON).copy(); base, _ = dark("yard", HZ_A); im.paste(base, (0, 0), base); x, y0 = MA; h = rise_a(t) if t < 6 else -122; y = y0 - h; k = 0
    if 0 <= b < 4:                                                                                       # 점화: 불빛이 땅·차량·발사관을 물들이고, 멀어질수록 약해진다
        k = min(1, b / .06) * flick(ts) * 1.15 * math.exp(-max(0, h - 40) / 230); d_, _, s = day("yard", HZ_A); im = L.firelight(im, d_, s, k)
    if a >= 0:
        g = out_cubic(clamp(a / .5)); fd = 1 - .75 * seg(a, 2.6, 5.0)                                     # 차가운 가스: 입구에서 확 퍼지고 천천히 가라앉음
        im = L.smoke(im, [(MO[0] + (i - 3) * 13 * g + math.sin(i * 2.1) * 6 - a * 3, MO[1] - 4 - (3 - abs(i - 3)) * 8 * g + abs(i - 3) * 4 * a, (10 + (i * 5) % 9) * g) for i in range(7)], 4, GAS if b < 0 else HOT if b < 1.6 else GAS[:3] + (S[1],), fd, 11, t=ts)
    if b >= 0:                                                                                           # 배기 연기 기둥 + 땅에 깔리는 연기
        n = int(min(13, h / 20)); im = L.smoke(im, [(x + math.sin(i * 1.7) * (3 + b * 2) - b * i * .7, y0 - 22 - i * 20, min(24, 5 + (b * 7 + 4) * (1 + .1 * math.sin(i * 3)))) for i in range(n)], 6, HOT if b < 1.9 else (K[0], K[1], K[2], S[1]), .95 - .35 * seg(b, 2, 3.4), 12, t=ts)
        gq = out_cubic(clamp(b / 1.1)); im = L.smoke(im, [(x + sx * (22 + i * 27) * gq, 470 - 3 * i - (i % 2) * 5, (9 + i * 3.2) * gq) for sx in (-1, 1) for i in range(5)], 7, HOT if b < 1.6 else (K[0], K[1], K[2], S[1]), .9 - .5 * seg(b, 1.8, 3.4), 12, t=ts)
    if a >= 0 and y > -80:
        if b >= 0: im = plume(im, x, y - 2, ts, min(1, b / .12) * (1 + .35 * min(1, b)), 12, 62)
        im, m = paste(im, spr("yardm"), 0, y - MA[1], tube_keep("yard", HZ_A, tuple(MO)))
        if b >= 0: im = L.light_splash(im, m, x, y, 66, K[4], K[5], .9)
        if 0 <= b < .07: px.star(ImageDraw.Draw(im), x, y + 6, 46)
        elif 0 <= b < .14: px.star(ImageDraw.Draw(im), x, y + 6, 26)
    if 0 <= a < .5: im = L.streaks(im, MO[0], MO[1] - 4, -90, 38, 14, 14 + a * 60, 30 + a * 120, 3, (CREAM[1], S[1]))
    if t > F0: im = L.smoke(im, [(MO[0] + 6 * math.sin(ts + i) + i * 3, MO[1] - 5 - i * 9, 4 + i * 1.7) for i in range(6)], 9, GAS, .55, 9, t=ts)
    im = L.dust(im, t, 34, 5, 330, 600, -20, (K[2], S[1], K[3] if k > .2 else K[1]))
    return meadow(im, t, 556, 3, 5 * t if t < F0 else 5 * (t - T), k * .9)

# ---------------- B) 핫 런치 단면 (5.2~17초) ----------------
AH = anc("hot"); TB = AH["bot"]; TM = AH["mouth"]; MT = anc("hotm")["tail"]; PLY = AH["pl"][1]; UPX = AH["up"][0]
@lru_cache(4)
def hot_back(dr, tw, mx=-60):
    im = sky(168, dr, tw, (mx, 152, 10), 5); v = .22 + .30 * (1 - np.clip((YS - 168) / 60, 0, 1)) + .45 * (L.fbm(XS / 16 + dr * .15, YS / 2.2, 4) - .5) + .35 * np.exp(-((XS - 290) / 22) ** 2) * (YS < 240)
    im = put(im, L.steps(np.clip(v, 0, 1), SEA + (S[1],), .6), YS >= 168); return put(im, L.steps(np.clip(.42 - (YS - 495) / 330 + .5 * (L.fbm(XS / 30 + dr * .06, YS / 9, 8) - .5), 0, 1), SEA, .6), YS > 495)
@lru_cache(None)
def hot_layer(i):
    n = f"brk{i}" if i else "hot"; t, cls = dark(n); im = Image.fromarray(np.asarray(t)[..., :3].copy()); ob = np.asarray(t)[..., 3] > 0; im = L.hatch(im, ob & (cls == "sec"), K[1], 1, 5); a = np.array(t); a[..., :3] = np.asarray(im)
    ins = ob & (cls == "dark") & (XS > TB[0] - 44) & (YS < 486); return Image.fromarray(a), cls, ins, ob
def hrise(t): return 0 if t < 6.3 else 62 * in_out(seg(t, 6.3, LEAVE + .6)) * 1.0 if t < LEAVE else 62 * in_out(seg(LEAVE, 6.3, LEAVE + .6)) + 60 * (t - LEAVE) + 330 * (t - LEAVE) ** 2
def path(u):
    """배기 흐름 길: 노즐 아래 → 바닥 방 → 오른쪽 굴뚝 → 갑판 위"""
    P = ((TB[0], 0), (TB[0], PLY - 4), (UPX, PLY - 2), (UPX, 236), (UPX, 196)); return P
def scene_b(t):
    ts = step(t, 15); fail = t >= FAIL; b = t - (FAIL + .35 if fail else IGN2); i = int(round(8 * out_cubic(seg(t, BULGE, 16.4)))) if fail else 0
    lay, cls, ins, ob = hot_layer(i); im = hot_back(int(t * 4), int(t * 5) / 5, -60).copy(); im.paste(lay, (0, 0), lay); dy = 0 if fail else hrise(t); ty = MT[1] - dy; on = b >= 0; heat = clamp(b / .3) * (1 - (0 if fail else seg(t, 12.4, 13.8)))
    wallm = ob & (cls == "sec") & (XS > TB[0] - 50) & (XS < UPX + 28)
    if on:
        k = heat * flick(ts, .10); d_, _, s = day("hot"); im = L.firelight(im, d_, s, 1.15 * k, YS > min(ty, 470) - 14)
        if t > 9.5 and not fail: im = put(im, L.RED, wallm & (.62 * seg(t, 9.5, 12) * (1 - .55 * seg(t, 12.8, 14)) > BT)); im = put(im, K[4], wallm & (.40 * seg(t, 10.5, 12) * (1 - seg(t, 12.6, 14)) > BT))   # 벽이 달아오름
        if t > 11 and not fail: im = L.light_splash(im, ob & (YS < 262) & ~ins, UPX - 20, 226, 84, L.RED, K[4], .95 * seg(t, 11, 11.8) * (1 - .6 * seg(t, 12.8, 14)))                                   # 갑판도
        f = im; X0 = TB[0]; P = []; y0 = max(ty, 238); ht = heat * (1 - (0 if fail else seg(t, 11.7, 12.9)))
        for q in range(13):
            u = (q / 13 + ts * 1.7) % 1; P.append((X0 + 5 * math.sin(q * 2 + ts * 9), y0 + 6 + (PLY - y0) * u, 27 + 4 * math.sin(q), 36, 0))
        P += [(X0 + (UPX - X0) * ((q / 5 + ts * 1.5) % 1), PLY - 1, 26, 17, 0) for q in range(5)]; f = L.fire(f, P, 3, 13, t=ts * 3, heat=ht, rag=.5)
        f = L.fire(f, [(X0, ty + 20, 13, 34, 0), (X0, ty + 48, 10, 36, 0)], 9, 9, t=-ts * 3, heat=heat, rag=.3); up = [(UPX, PLY - 10 - (PLY - 236) * ((q / 15 + ts * 1.3) % 1), 19 + 3 * math.sin(q * 2.3), 38, 0) for q in range(15)]; f = L.fire(f, up, 5, 11, t=ts * 5, heat=heat)
        im = clip(im, f, ins & ((YS > ty - 2) | (XS > TB[0] + 50)))
        g = clamp((b - .15) / .5) * (heat if not fail else 1); im = L.smoke(im, [(UPX - 4 - q * 4 + 4 * math.sin(ts * 2 + q), 232 - q * 17, (11 + q * 4) * g) for q in range(5)], 6, HOT, .95 * min(1, g * 1.3), 12, t=ts * 2)
        im = L.fire(im, [(UPX, 226, 16 * g, 26 * g, 0), (UPX - 3, 206, 12 * g, 20 * g, 0)], 4, 9, t=ts * 3, heat=heat)
    if ty > -170 and t < 14 or fail:
        shx = (1, -1, 0)[int(t * 15) % 3] if on and (fail or t < LEAVE) else 0; front = ins | (YS < 246) if not fail else ins | (YS < 246)
        im, m = paste(im, spr("hotm"), shx, -dy, front | (YS < 470) & (np.abs(XS - TB[0]) < 27))
        if on: im = L.light_splash(im, m, TB[0], ty + 4, 70, K[4], K[5], .85 * heat)
        if not fail and t > LEAVE: im = plume(im, TB[0], ty, ts, 1.2, 15, 80) if ty < 240 else im
    if fail and on:                                                                                      # 갇힌 불꽃: 위로 되밀리고 관이 부풀어 갈라짐
        g = out_cubic(clamp(b / 1.4)); f = L.fire(im, [(TB[0] + sx * 24, 420 - 150 * ((q / 6 + ts * .9) % 1) * g, 13, 30, 0) for sx in (-1, 1) for q in range(6)], 7, 10, t=ts * 3); im = clip(im, f, ins)
        im = L.smoke(im, [(TB[0] + 7 * math.sin(ts * 1.5 + q) - q * 3, 238 - q * 16, (13 + q * 4) * g) for q in range(6)], 6, HOT, .95, 13, t=ts * 2); im = L.fire(im, [(TB[0] - 12, 232, 12 * g, 22 * g, 0), (TB[0] + 13, 230, 11 * g, 25 * g, 0)], 4, 9, t=ts * 3)
        if t > BULGE:
            for sx in (-1, 1): im = L.light_splash(im, wallm, TB[0] + sx * 34, 356, 60, L.RED, K[4], 1.1); im = L.streaks(im, TB[0] + sx * 40, 356, 90 - sx * 90, 40, 12, 4 + int(ts * 90) % 22, 30, 4 + int(ts * 15), (K[5], K[4]))
            for q in range(3): im = L.debris(im, t - BULGE - q * .5, 14, TB[0] + (-1) ** q * 40, 350, 6 + q, (30, 120), (-200, 20), cols=(K[4], K[5], S[1]))
    return L.dust(im, t * 2, 26, 11, 190, 480, -14, (K[3], K[4], S[1]))

# ---------------- C) 콜드 런치 단면 (17~24초) ----------------
HZ_C = anc("cold")["hz"][1]; AC = anc("cold"); CM, CBT = AC["mouth"], AC["bot"]; CT = anc("coldm")["tail"]; SB = anc("coldm")["sab"]
def crise(t):
    b = t - IGN3; full = CT[1] - CM[1]
    if t < GEN: return 0
    if t < EXIT: return full * (.12 * seg(t, GEN, EXIT) + .88 * seg(t, GEN, EXIT) ** 1.9)
    if b < 0: return full + 32 * out_cubic(seg(t, EXIT, IGN3 - .1)) * 1.0
    return full + 32 + 16 * b + 80 * b * b
@lru_cache(None)
def cold_layer():
    t, cls = dark("cold", HZ_C); ob = np.asarray(t)[..., 3] > 0; im = L.hatch(Image.fromarray(np.asarray(t)[..., :3].copy()), ob & (cls == "sec"), K[1], 1, 5); a = np.array(t); a[..., :3] = np.asarray(im); return Image.fromarray(a), cls, ob & (cls == "dark") & (np.abs(XS - CM[0]) < 34) & (YS > CM[1] - 8)
@lru_cache(None)
def split_ms():
    s = np.array(spr("coldm")); a, b = s.copy(), s.copy(); a[YS > CT[1] + 1, 3] = 0; b[YS <= CT[1] + 1, 3] = 0; return Image.fromarray(a), Image.fromarray(b)
def scene_c(t):
    ts = step(t, 15); b = t - IGN3; im = hills(HZ_C, int(t * 4), int(t * 5) / 5, MOON).copy(); lay, cls, ins = cold_layer(); im.paste(lay, (0, 0), lay); h = crise(t); y = CT[1] - h; k = 0; ms, sab = split_ms(); g = clamp((t - GEN) / .4)
    if b >= 0: k = min(1, b / .06) * flick(ts) * 1.15 * math.exp(-max(0, h - 150) / 230); d_, _, s = day("cold", HZ_C); im = L.firelight(im, d_, s, k)
    if g > 0:                                                                                            # 가스: 바닥에서 솟아 받침판을 민다(차가운 회색)
        sy = max(y + 8, CM[1] - 10); fd = 1 - .45 * seg(t, EXIT + .6, 24); n = 14
        f = L.smoke(im, [(CM[0] + 13 * math.sin(q * 2.4 + ts * 3), CBT[1] - 6 - (CBT[1] - 6 - sy) * ((q / n + ts * .8) % 1), 17) for q in range(n)], 4, GAS, fd, 9, t=ts * 4); d = ImageDraw.Draw(f)
        for q in range(12):                                                                              # 위로 달리는 가스 줄
            u = (q * .618 + ts * 1.6) % 1; X = CM[0] - 26 + (q * 17) % 52; Y = CBT[1] - 12 - (CBT[1] - 12 - sy) * u; d.line([X, Y, X, Y - 9], fill=CREAM[2] if q % 2 else CREAM[1])
        im = clip(im, f, ins & (YS > y + 5)); gl = L.fire(im, [(CM[0], CBT[1] - 21, 13, 15 * flick(ts) * (1 - .8 * seg(t, EXIT, 22)), 0)], 5, 7, t=ts * 3); im = clip(im, gl, (YS > sy) & (YS < CBT[1]))
    if t >= EXIT - .15:
        a = t - EXIT + .15; q_ = out_cubic(clamp(a / .6)); im = L.smoke(im, [(CM[0] + (i - 3) * 14 * q_ - a * 2, CM[1] - 3 - (3 - abs(i - 3)) * 7 * q_ + abs(i - 3) * 3 * a, (10 + (i * 5) % 8) * q_) for i in range(7)], 4, GAS if b < 0 else HOT, 1 - .6 * seg(a, 1.6, 3.4), 11, t=ts)
        if a < .5: im = L.streaks(im, CM[0], CM[1] - 4, -90, 40, 14, 14 + a * 60, 30 + a * 110, 3, (CREAM[1], S[1]))
    if b >= 0: im = L.smoke(im, [(CT[0] + math.sin(i * 1.7) * 4, CM[1] - 34 - i * 20, min(22, 5 + b * 8)) for i in range(int(min(12, (h - 130) / 20)))], 6, HOT, .95, 12, t=ts); im = plume(im, CT[0], y - 2, ts, min(1, b / .12) * 1.2, 11, 58)
    keep = ins | (YS < CM[1] - 4) | (YS < CBT[1]) & (np.abs(XS - CM[0]) < 30); w = (1, -1, 0)[int(t * 15) % 3] if GEN < t < EXIT else 0; im, m = paste(im, ms, w, -h, keep)
    if b >= 0: im = L.light_splash(im, m, CT[0], y, 60, K[4], K[5], .9)
    c = t - EXIT - .15                                                                                  # 받침판은 관을 나온 뒤 떨어져 나간다
    if c < 0: im, _ = paste(im, sab, w, -h, keep)
    elif c < 1.6: im, _ = paste(im, sab, 46 * c, -(CT[1] - CM[1]) - 30 * c + 95 * c * c, YS < 500)
    if 0 <= b < .07: px.star(ImageDraw.Draw(im), CT[0], y + 6, 44)
    elif 0 <= b < .14: px.star(ImageDraw.Draw(im), CT[0], y + 6, 24)
    return meadow(L.dust(im, t, 34, 5, 330, 600, -20, (K[2], S[1], K[1])), t, 562, 5, 5 * t, k * .9)

# ---------------- D) 잠수함 (24~27초) ----------------
HAT = anc("sub")["hat"]; NT = anc("subm")["tail"]; HY = 322; NLEN = NT[1] - anc("subm")["nose"][1]
def srise(t):
    a, b = t - SUBP, t - IGN4
    if a < 0: return -NLEN - 4
    if b < 0: return -NLEN - 4 + (NLEN + 96) * out_cubic(clamp(a / 1.6)) ** .85
    return 92 + 14 * b + 88 * b * b
@lru_cache(None)
def sub_layers():
    """물속 색으로 물들인 잠수함"""
    t, cls, s = L.toon3(D, "sub"); a = np.array(t); m = {S[0]: SEA[0], S[1]: SEA[1], CREAM[1]: SEA[2], K[1]: SEA[0], K[2]: SEA[1], K[5]: S[1], K[0]: INK, CREAM[2]: S[1]}; o = a.copy()
    for c, n in m.items(): o[(a[..., :3] == c).all(-1), :3] = n
    return Image.fromarray(o)
def scene_d(t):
    ts = step(t, 15); a, b = t - SUBP, t - IGN4; im = sky_t(t, HY, (96, 236, 14), 9); h = srise(t); y = NT[1] - h; ny = y - NLEN; k = min(1, max(0, b) / .06) * flick(ts) * math.exp(-max(0, h - 100) / 200) if b >= 0 else 0; x = NT[0]
    im = put(im, K[2], (YS > HY - 3) & (YS < HY + 2)); im = L.under(im, HY, t, 1.1 * k, x); bob = round(2 * math.sin(t * 1.1)); s = sub_layers(); im, m = paste(im, s, 0, bob)
    if k: im = L.light_splash(im, m, x, HY + 10, 120, K[3], K[4], .55 * k)
    if a >= 0:
        im = L.smoke(im, [(x + 9 * math.sin(q * 2.3 + ts * 3), HAT[1] - (HAT[1] - max(HY + 4, y)) * ((q / 9 + ts * .9) % 1), 11 + 3 * (q % 3)) for q in range(9)], 4, (SEA[1], SEA[2], S[1], CREAM[1]), .9 - .5 * seg(a, 1.6, 2.7), 8, t=ts * 3); im = L.bubbles(im, t, x, HAT[1], HY + 5, 44, 20, 4, 70)
    if a >= 0:
        keep = YS < HAT[1] + bob; im, m = paste(im, spr("subm"), 0, y - NT[1], keep); wet = m & (YS > HY)
        im = put(im, SEA[2], wet & (BT > .55))
        if y > HY: im = L.smoke(im, [(x - 13, y - NLEN * .4, 7), (x + 13, y - NLEN * .55, 7), (x, y + 4, 12)], 5, (SEA[1], SEA[2], S[1], CREAM[1]), .8, 7, t=ts * 3)
    br = SUBP + .52                                                                                      # 머리가 수면을 뚫는 순간
    if t >= br:
        c = t - br; g = out_cubic(clamp(c / .45)) * (1 - .55 * seg(c, .7, 1.9)); im = L.smoke(im, [(x + (q - 3) * 15 * g, HY - 5 - (3 - abs(q - 3)) * 13 * g, (9 + (q * 5) % 7) * g) for q in range(7)], 4, (S[1], CREAM[1], CREAM[1], CREAM[2]) if not k else (K[3], K[4], CREAM[1], CREAM[2]), .95, 8, t=ts * 2)
        for q in range(3): im = L.debris(im, c - q * .12, 26, x + (q - 1) * 16, HY - 3, 5 + q, (40, 150), (-150, -30), 230, 1.3, (CREAM[1], S[1], CREAM[2]))
        im, m = paste(im, spr("subm"), 0, y - NT[1], YS < HY - 2)
    if b >= 0:
        im = L.smoke(im, [(x + math.sin(i * 1.7) * 4, HY - 16 - i * 17, min(20, 4 + b * 9)) for i in range(int(min(12, (HY - y) / 18)))], 6, HOT, .95, 11, t=ts); im = plume(im, x, y - 2, ts, min(1, b / .12) * 1.15, 9, 46); im, m = paste(im, spr("subm"), 0, y - NT[1], YS < HY); im = L.light_splash(im, m, x, y, 46, K[4], K[5], .9)
        if b < .07: px.star(ImageDraw.Draw(im), x, y + 5, 40)
        elif b < .14: px.star(ImageDraw.Draw(im), x, y + 5, 22)
    return L.dust(im, t, 24, 8, HY + 20, 620, -9, (SEA[2], S[1], SEA[2]))

# ---------------- E) 구름 위를 오르는 대형 미사일 (27~30초) ----------------
FT, FN = anc("fly")["tail"], anc("fly")["nose"]
def scene_e(t):
    ts = step(t, 15); a = t - E0; im = sky_t(t, 560, (62, 262, 17), 13, 26); vx, vy = FT[0] - FN[0], FT[1] - FN[1]; n = math.hypot(vx, vy); vx, vy = vx / n, vy / n; f = flick(ts); dx, dy = 3 * math.sin(t * 2.1), 14 - 9 * a + 2 * math.sin(t * 3.3); x, y = FT[0] + dx, FT[1] + dy
    for lay, (yy, r, sp, cols) in enumerate(((470, 34, 30, (K[0], K[1], K[1], K[2])), (530, 46, 62, (K[0], K[1], K[2], S[1])), (606, 62, 120, (K[0], K[1], K[2], S[1])))):   # 아래로 흘러가는 구름 바다 3겹
        im = L.smoke(im, [((q * 61 + lay * 23 - a * sp) % (W + 120) - 60, yy + 12 * math.sin(q * 2.2) + a * sp * .35, r * (.8 + .3 * math.sin(q * 1.9))) for q in range(8)], 12 + lay, cols, 1, 17, t=t * .3)
        if lay == 1:
            im = L.smoke(im, [(x + vx * (70 + q * 24) + 4 * math.sin(q * 2 + ts * 3), y + vy * (70 + q * 24), 15 + q * 6) for q in range(9)], 6, HOT, 1, 13, t=-ts * 4)
    cloud = YS > 440; im = L.light_splash(im, cloud, x - 60, 520, 170, K[3], K[4], .55 * f); an = math.degrees(math.atan2(vy, vx))
    im = L.fire(im, [(x + vx * 62, y + vy * 62, 84 * f, 31, an), (x + vx * 118, y + vy * 118, 62, 25 * f, an)], 3, 14, t=-ts * 5); im = L.fire(im, [(x + vx * 26, y + vy * 26, 48 * f, 19, an)], 8, 10, t=-ts * 5, rag=.25)
    im = L.streaks(im, x + vx * 60, y + vy * 60, an, 26, 14, 30, 150, 4 + int(ts * 15)); b_, _ = dark("fly"); im, m = paste(im, b_, dx, dy); d_, _, s = day("fly"); c = Image.new("RGBA", (W, H)); c.paste(d_, (int(round(dx)), int(round(dy)))); im = L.firelight(im, c, np.roll(s, (int(round(dy)), int(round(dx))), (0, 1)), f)
    return L.streaks(im, 180 - vx * 420, 300 - vy * 420, an, 34, 12, 150 + (a * 300) % 160, 520, 40 + int(ts * 15), (K[2], S[1]))

# ---------------- 두 방식을 나란히, 빠르게 (옛 30초부터) ----------------
def scene_x(t):
    u = t - F0; a = np.asarray(scene_b(5.9 + 5 * min(u, 1.3) + .7 * max(0, u - 1.3))); b = np.asarray(scene_c(17.3 + 3.4 * min(u, 1.6) + .68 * max(0, u - 1.6))); o = np.empty_like(a)
    o[:, :180] = a[:, TB[0] - 90:TB[0] + 90]; o[:, 180:] = b[:, CM[0] - 90:CM[0] + 90]; o[:, 176:184] = INK; o[:, 178:182] = GOLD[1]; return Image.fromarray(o)

# ---------------- 카메라 ----------------
def scene_at(t):
    if t < B0:
        u = in_cubic(seg(t, 4.2, B0)); c = in_out(seg(t, 4.0, 4.75)); return scene_a, 180 + (MO[0] - 180) * c, 340 + (MO[1] + 10 - 340) * c, 1.08 - .08 * out_cubic(seg(t, 0, 1.4)) + .05 * in_out(seg(t, 1.6, 4.2)) + 5 * u, ov_a
    if t < C0:
        z = 1.0 + .55 * (1 - out_cubic(seg(t, B0, B0 + .9))) + .10 * in_out(seg(t, 7.6, 10.6)) * (1 - in_out(seg(t, 10.8, 11.6))) + .22 * in_out(seg(t, 14.2, 15.4)); return scene_b, 172, 352, z, ov_b
    if t < D0: z = 1.0 + .85 * (1 - in_out(seg(t, 18.6, 20.4))) - .0; return scene_c, 214, 398, z + .04 * seg(t, 21.7, 24), ov_c
    if t < E0: return scene_d, 200, 330, 1.10 - .10 * out_cubic(seg(t, D0, D0 + 1.2)), ov_d
    if t < F0: return scene_e, 190, 300, 1.12 - .12 * out_cubic(seg(t, E0, E0 + 1.0)) + .05 * seg(t, 28, 30), ov_e
    return scene_x, 180, 320, 1.0 + .02 * seg(t, F0, F0 + 3.4), ov_x
def scr(cx, cy, z, x, y): x0, y0 = clamp(cx - W / z / 2, 0, W - W / z), clamp(cy - H / z / 2, 0, H - H / z); return (x - x0) * z, (y - y0) * z
def at(t, x, y): _, cx, cy, z, _ = scene_at(t); return scr(cx, cy, max(1, z), x, y)

# ---------------- 글자(고정층) ----------------
def pop(t, t0, d=.35, h=18): return max(0, int(round(-h * (1 - out_back(seg(t, t0, t0 + d)))) + h // 9)) if t < t0 + d else 0
def lab(h, t, x, y, bx, by, s, side="l"):
    p = at(t, x, y); w = int(max(FB11.getlength(s), FB11.getlength(px.en(s) or ""))) + 10; ex = bx - w - 2 if side == "r" else bx; leader(ImageDraw.Draw(h), [int(p[0]), int(p[1]), ex if side == "l" else ex + w // 2, by + 8], GOLD[1]); tag(h, (ex, by), s)
def card(h, t, t0, x0, x1, small, large, c=L.RED):
    """작전 문서 카드: 윗줄·큰 줄·영어 한 줄"""
    if t < t0: return
    y = pop(t, t0); d = sign(h, [x0, 104, x1, 192]); m = (x0 + x1) // 2; text(d, (max(x0 + 27, int(m + 8 - FB22.getlength(small) / 2)), 113), small, INK, FB22, "lt"); text(d, (m, 140 + y), large, c, FB22, "mt"); V.sub(h, m, 168, f"{small} {large}")
def pick(h, t, hot, t0=-1, y=444):
    for k in (0, 1): V.badge(h, (72, 206)[k], y, "12"[k], t, t0 + .15 * k, 2, "hot" if hot == k else "", 0, label=("안에서", "밖에서")[k])
def ov_a(h, t):
    if t < 3.6: V.ask(h, t, -1, "내가 쏜다면 엔진은", "어디서 켤까?"); V.timer(h, t, .6, 3.5); pick(h, t, V.turn(t, .6, 2, .36))
    elif t < 5.05: card(h, t, 3.6, 34, 326, "가스로 먼저 밀어내는", "콜드 런치")
def ov_b(h, t):
    if B0 + .2 <= t < 8: card(h, t, B0 + .2, 20, 230, "1 안에서 켜면", "핫 런치"); t >= IGN2 and chip(h, (20, 204), "관 안에서 점화", ramp=RED)
    elif 8 <= t < 10.95:
        n = 2700 if t >= 9.4 else int(2700 * seg(t, 8.1, 9.4)); r = title(h, 136, 114, f"{n:,}", GOLD[1], 3, w=3); title(h, r[2] + 24, r[3] - 26, "℃", CREAM[2], 1); t >= 9.4 and (title(h, r[2] + 30, r[1] + 2, "넘게", CREAM[2], 1), px.en_out(h, 130, r[3] + 5, "2,700℃ 넘게"))
        if t >= 8.6 and t < 10.6: lab(h, t, UPX, 330, 292, 300, "배기 통로", "r")
    elif LEAVE + .1 <= t < 13.9: card(h, t, LEAVE + .1, 150, 338, "그 불꽃이", "달군다"); t >= 11.9 and lab(h, t, TB[0] - 34, 350, 20, 392, "발사관"); t >= 12.4 and lab(h, t, 20, 238, 20, 282, "갑판")
    elif FAIL + .1 <= t < C0 - .1: card(h, t, FAIL + .1, 20, 240, "엔진이 고장 나면", "발사관 손상"); t >= 15.2 and t < 16.8 and lab(h, t, TB[0] + 42, 356, 292, 402, "부풀어 갈라짐", "r")
def ov_c(h, t):
    if t < C0 + .2: return
    d = sign(h, [20, 104, 186, 226]); px.text(d, (110, 112), "콜드 런치", L.RED, FB22, "mt")
    for k, (s_, t0) in enumerate((("가스발생기 작동", GEN), ("가스가 밀어냄", GEN + 1.0), ("관 밖에서 점화", IGN3))):
        y = 138 + k * 28
        if t >= t0: d.polygon([(28, y + 2), (28, y + 10), (34, y + 6)], fill=E[2] if k < 2 else L.RED)
        else: d.rectangle([30, y + 5, 31, y + 6], fill=STEEL[1])
        text(d, (42, y), s_, INK if t >= t0 else STEEL[1], FB11); text(d, (42, y + 13), px.en(s_) or "", px.RED_EN if t >= t0 else STEEL[1], FB11)
    if 17.7 <= t < 19.6: lab(h, t, AC["gg"][0], AC["gg"][1], 292, 430, "가스발생기", "r")
    if 19.6 <= t < 20.5: lab(h, t, CM[0] - 10, CBT[1] - 60, 20, 330, "가스")
def ov_d(h, t):
    card(h, t, D0 + .2, 20, 206, "잠수함 미사일", "물 밖 점화", O[1] if t < IGN4 else L.RED)
    if D0 + .9 <= t < IGN4: chip(h, (20, 204), "증기로 밀어 올린다")
def ov_e(h, t):
    card(h, t, E0 + .2, 20, 222, "대형 탄도미사일", "대부분 콜드", O[1])
    if .9 <= t - E0 < 2.8: chip(h, (20, 204), "더 신기한 원리는 프로필에")
def ov_x(h, t):
    """장단점 대결: 장치 한 판, 발사관 한 판"""
    u = t - F0; k = u >= 1.75; a = F0 + (1.75 if k else .1)
    for j, (x0, x1) in enumerate(((20, 174), (186, 338))): card(h, t, a + .18 * j, x0, x1, ("1 장치가", "2 장치가", "1 관이", "2 관이")[j + 2 * k], ("단순", "복잡", "뜨겁다", "덜 뜨겁다")[j + 2 * k], (O[1], L.RED, L.RED, O[1])[j + 2 * k])
def ov_f(h, t): V.ask(h, t, NZ + .05, "내가 설계한다면", "나는 몇 번?"); pick(h, t, V.turn(t, NZ + .7, 2, .36), NZ + .25)

# ---------------- 타임라인 ----------------
CAPS = [(b["t"][0], b["t"][1], b["caption"], b["hl"]) for b in json.load(open(f"{px.ROOT}/mil/specs/MD158.json", encoding="utf-8"))["beats"]]
NZ = 33.4; SEG = [(0, B0, 0, B0, None, .15), (B0, FAIL, B0, FAIL, None, .15), (FAIL, C0, FAIL, C0, None, .2), (C0, D0, C0, D0, None, .2), (D0, E0, D0, E0, None, .15), (E0, F0, E0, F0, None, .2), (F0, NZ, F0, F0 + 3.4, None, .2), (NZ, T, 0, T - NZ, ov_f, .14)]      # (새 시작, 새 끝, 옛 시작, 옛 끝, 새 글자, 다음 장면과 섞는 시간)
SHAKES = [(POP, 2), (IGN, 3), (IGN2, 3), (LEAVE, 2), (FAIL + .35, 2), (BULGE, 3), (GEN, 2), (EXIT, 2), (IGN3, 3), (SUBP + .52, 2), (IGN4, 3), (F0 + .2, 2), (F0 + 1.29, 2), (NZ + POP, 2), (NZ + IGN, 3)]
SFX = [(0.0, "whoosh_soft"), (POP, "pop_low"), (POP + .05, "whoosh_rise"), (IGN, "launch_roar"), (2.6, "pop_8bit"), (3.6, "blip"), (4.2, "whoosh_rise"), (B0, "clank"), (IGN2, "launch_roar"), (7.2, "blip")] + \
      [(8.1 + i * .13, "tick") for i in range(10)] + [(9.4, "coin_get"), (10.2, "blip"), (LEAVE, "whoosh_rise"), (11.3, "launch_roar"), (12.4, "buzz_down"), (13.4, "blip"), (FAIL, "pop_low"), (FAIL + .35, "zap"), (BULGE, "hit_crunch"), (15.5, "alarm_2tone"), (16.3, "clank"),
      (C0, "whoosh_soft"), (GEN, "clank"), (GEN + .2, "whoosh_rise"), (18.5, "tick"), (19.6, "blip"), (EXIT, "pop_low"), (EXIT + .05, "whoosh_rise"), (IGN3, "launch_roar"), (23.6, "whoosh_soft"), (SUBP, "pop_low"), (SUBP + .1, "whoosh_soft"), (SUBP + .52, "hit_crunch"), (IGN4, "launch_roar"),
      (E0, "launch_roar"), (E0 + .8, "blip"), (28.6, "whoosh_soft"), (F0, "whoosh_soft"), (F0 + .2, "pop_low"), (F0 + .7, "blip"), (F0 + 1.3, "blip"), (32.2, "radar_ping"), (33.2, "tick"), (33.6, "tick")]
SFX = [q for q in SFX if q[0] < F0 and q[0] not in (2.6, 3.6, E0 + .8)] + V.think(.6, 3.5) + [(3.6, "pop_low"), (E0 + .9, "blip"), (F0, "whoosh_rise"), (F0 + .1, "launch_roar"), (F0 + .28, "pop_low"), (F0 + .9, "whoosh_soft"), (F0 + 1.29, "launch_roar"), (F0 + 1.75, "clank"), (F0 + 1.93, "clank"), (F0 + 2.6, "tick"), (F0 + 3.0, "tick")]
SFX += [(NZ, "whoosh_soft"), (NZ + .25, "pop_8bit"), (NZ + .4, "pop_8bit"), (NZ + POP + .05, "whoosh_rise"), (NZ + IGN, "launch_roar")] + [(NZ + .7 + .36 * k, "blip_soft") for k in range(7)]; SFX.sort()
def seg_at(t): return next((g for g in SEG if g[0] <= t < g[1]), SEG[-1])
def shot(t): g = seg_at(t); q = g[2] + (t - g[0]) * (g[3] - g[2]) / (g[1] - g[0]); fn, cx, cy, z, ov = scene_at(q); return px.cam(px.limit(fn(q), 20 if fn is not scene_x else 30), cx, cy, max(1, z))
def lab_over(t): g = seg_at(t); q = g[2] + (t - g[0]) * (g[3] - g[2]) / (g[1] - g[0]); return (lambda h, _: g[4](h, t)) if g[4] else (lambda h, _: scene_at(q)[4](h, q))
def _fr(t):
    out = shot(t); g = seg_at(t); a = g[1] - g[5]
    if t >= a: out = px.dissolve(out, shot(g[1] + .001 if g[1] < T else 0), seg(t, a, g[1]))
    out = px.shake(out, t, SHAKES); out = overlay(out, t, lab_over(t)); return px.hud(out, t, CAPS)
frame = V.cover(_fr, lambda h, t: pick(h, 9, -1, y=452))

if __name__ == "__main__":
    if "--preview" in sys.argv: px.render_video(frame, T, OUT, "MD158", SFX, (), only=[float(x) for x in sys.argv[sys.argv.index("--preview") + 1:]])
    else: px.render_video(frame, T, OUT, "MD158", SFX, (), bgm="lab"); print("done")
