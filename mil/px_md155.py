"""MD155 드론은 어떻게 제자리에 떠 있을까(원리 과학, 픽셀 v3, 35.5초, 맑은 낮: 무기가 아닌 카메라 드론의 원리). 3D = mil/assets_px_quad.py → px3/MD155. 사용법은 mil/V3_GUIDE.md
흐름: 드론이 팽이처럼 돈다 → 4개 중 2개는 거꾸로? → 모두 한쪽이면 몸통이 돈다 + '바람까지 불면?'을 먼저 연다 → 답: 서로 지운다 → 대각선 짝, 바람이 흔들기 시작 → 제자리에서 밀려남 → 기울기 → 높이 → 자리를 하나씩 되찾음(할 일 표) → 되찾은 직후 팔로우 칩 → 드는 힘=중력 → 다시 돌기 시작(첫 장면)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone; px_tone.day()
from px_kit3 import *
import px_vote as V, px_ppl as PP, px_tank_mat as TK; TK.setup()
px.SAFE = True
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.9; BGM = "recon"
ep = Ep(ID, T, D, colors=56); A = ep.anc
T1B, T3, T4, T5, T6, T7, T8, T9, T10 = 2.2, 4.2, 8.0, 12.0, 15.2, 18.8, 23.3, 27.1, 31.3
@lru_cache(None)
def have(n, i):
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps + 1e-6)))
@lru_cache(8)
def backdrop(hz): im = L.sky(hz, 5).copy(); return L.ridge(im, hz, 40, 15, (K[1], K[2], K[3]))
GR = L.RAMP["rice2"]
def grass(a, hz, gx=0.0):
    """풀밭 결: 땅 색(rice2)만 골라 원근에 맞춘 얼룩·풀 자국을 얹는다"""
    m = np.zeros(a.shape[:2], bool); lv = np.zeros(a.shape[:2], np.float32)
    for k, c in enumerate(GR): q = (a[..., :3] == c).all(-1) & (a[..., 3] > 0); m |= q; lv[q] = (.18, .55, .92)[k]
    zz = np.clip(YS - hz, 6, None); X = (XS - 180 + gx) / zz; v = L.fbm(X * 9 + 40, 900 / zz, 12, 4) * .55 + L.fbm(X * 60 + 7, YS / 3.2, 5, 3) * .45
    a = a.copy(); a[m, :3] = L.steps(np.clip(lv * .62 + (v - .5) * 1.5 + .20, 0, 1), (GR[0], (70, 90, 46), GR[1], (134, 146, 74), GR[2]), .5)[m]; return a
@lru_cache(12)
def layer(q, hz): return Image.fromarray(grass(np.array(PP.seq(D, q, None, hz)), hz))
def lay(n, i, t): q = K0(n, i); h0 = int(A(q)["hz"][1]); hz = max(60, min(560, h0)); im = backdrop(hz).copy(); s = layer(q, hz if h0 > 0 else -260); im.paste(s, (0, 0), s); return im, A(q)
def air(im, t, front=True): im = L.dust(im, t, 24, 5, 230, 600, -20, (K[5], CREAM[1], E[2])); return L.meadow(im, t, 598, 3, 0, 120) if front else im
def wind(im, t, k=1.0, n=15, seed=3, y0=180, y1=560):
    """왼쪽에서 오른쪽으로 부는 바람: 휘어 흐르는 빛줄기 + 날리는 풀잎"""
    if k <= .02: return im
    d = ImageDraw.Draw(im); rn = random.Random(seed)
    for j in range(int(n * k + .5)):
        y = rn.uniform(y0, y1); sp = rn.uniform(520, 820); ln = rn.uniform(70, 150); ph = rn.uniform(0, 9); x = (rn.uniform(0, 700) + sp * t) % 700 - 170; P = [(x + ln * q / 14, y + 7 * math.sin((x + ln * q / 14) / 38 + ph)) for q in range(15)]; d.line([(a, b + 1) for a, b in P[2:-1]], fill=(134, 194, 228), width=1); d.line(P, fill=CREAM[2], width=2 if j % 3 == 0 else 1)
    for j in range(int(12 * k)):
        sp = rn.uniform(300, 520); x = (rn.uniform(0, 460) + sp * t) % 460 - 50; y = rn.uniform(y0, y1) + 16 * math.sin(t * 6 + j); a = t * 9 + j; dx, dy = 5 * math.cos(a), 3 * math.sin(a); d.polygon([(x - dx, y - dy), (x + dy, y - dx * .6), (x + dx, y + dy), (x - dy, y + dx * .6)], fill=(L.RAMP["uni"][1], L.RAMP["rice"][2], L.RAMP["uni"][2])[j % 3], outline=INK)
    return im
def rings(im, p, t, r=60, c=(CREAM[2], K[5]), k=1.0):
    d = np.hypot(XS - p[0], YS - p[1])
    for j in range(2): u = (t * 1.1 + j / 2) % 1; im = L.put(im, c[j % 2], (np.abs(d - r * (.2 + u)) < 1.7) & (BT < 1.0 * (1 - u) * k))
    return im

# ---------------- 장면 그림 ----------------
def s1(t):
    if t < T1B:
        i = fr(t, 0, 27); im, a = lay("a", i, t); c = a["c"]; im = L.streaks(im, c[0], c[1], t * 700, 170, 9, 118, 158, int(t * 12), (CREAM[2], K[5])); return air(wind(im, t, .25), t)
    i = fr(t, T1B, 24); im, a = lay("b", i, t); return air(im, t, False)
def s3(t):
    i = fr(t, T3, 46); im, a = lay("c", i, t)
    if T3 + .55 < t < T3 + .95:
        for m_ in ("m1", "m2"): im = L.streaks(im, *a[m_], -90, 360, 16, 44, 62, 5, (K[5], CREAM[2]))
    u = t - T3
    if u > 1.8: c = a["c"]; im = L.streaks(im, c[0], c[1], t * 600, 140, 10, 150, 176, int(t * 12), (CREAM[2], K[5]))
    return air(wind(im, t, seg(t, T3 + 2.5, T3 + 2.9)), t, False)
def s4(t):
    i = fr(t, T4, 48); im, a = lay("d", i, t)
    if T4 + .9 < t < T4 + 1.3:
        for m_ in ("m1", "m2"): im = L.streaks(im, *a[m_], -90, 360, 16, 44, 62, 5, (K[5], CREAM[2]))
    h = t - T4 - 2.2
    if 0 <= h < .9: p = a["hit"]; im = L.streaks(im, *p, -90, 360, 26, 14 + 110 * h, 40 + 170 * h, 6, (CREAM[2], K[5])) if h < .4 else im; im = L.debris(im, h, 26, *p, 6, (60, 190), (-180, 180), 120, .9, ((222, 112, 36), (48, 78, 132), CREAM[2]))
    return air(im, t, False)
def s5(t):
    i = fr(t, T5, 38); im, a = lay("e", i, t)
    if t > T5 + 1.5: im = rings(im, a["c"], t, 60, k=1 - seg(t, T5 + 2.2, T5 + 2.6))
    return air(wind(im, t, seg(t, T5 + 2.1, T5 + 2.5)), t, False)
def s6(t): i = fr(t, T6, 43); im, a = lay("f", i, t); return air(wind(im, t, 1.25 - .55 * seg(t, T6 + 2.2, T7), 18), t)
def s7(t):
    i = fr(t, T7, 54); im, a = lay("g", i, t); im = rings(im, a["imu"], t, 70, k=1 - seg(t, T7 + 1.6, T7 + 2.0))
    if T7 + 1.5 < t < T7 + 3.4: p = a["lo"]; im = L.streaks(im, p[0], p[1], -90, 60, 8, 60, 96, int(t * 10), (CREAM[2], K[5]))
    return air(wind(im, t, .55, 14), t, False)
def s8(t): i = fr(t, T8, 46); im, a = lay("h", i, t); return air(wind(im, t, .30, 12), t)
def s9(t):
    i = fr(t, T9, 50); im, a = lay("i", i, t); im = rings(im, a["sat"], t, 44, k=seg(t, T9 + .2, T9 + .5) * (1 - seg(t, T9 + 1.8, T9 + 2.2)))
    if t > T9 + 2.6: im = L.debris(im, t - T9 - 2.95, 18, a["c"][0], a["c"][1], 6, (60, 160), (-180, 180), 90, .8, (K[5], CREAM[2], L.RAMP["rice"][2]))
    return air(wind(im, t, .30, 12), t)
def s10(t): i = fr(t, T10, 50); im, a = lay("j", i, t); return air(wind(im, t, 1.1 * seg(t, T10 + 2.7, T10 + 3.1), 16), t)

# ---------------- 글자(고정층) ----------------
def card(h, t, no, t0, small, large, c=INK):
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 192 + k], None); px.text(d, (190, 113 + k), small, INK, FB22, "mt"); px.text(d, (180, 140 + k), large, c, FB22, "mt"); V.sub(h, 180, 168 + k, f"{small} {large}")
_tag = tag
def tx(q, s): y = min(q[1], 446); return int(min(q[0], (290 if y > 258 else 338) - 10 - max(FB11.getlength(s), FB11.getlength(px.en(s) or "")))), y      # 영어 짝까지 안전 영역 안으로
def tag(h, p, q, s): _tag(h, p, tx(q, s), s)
at = lambda n, i, t, k: ep.at(t, *A(K0(n, i))[k])
def chip(h, t, t0, s, x=22, y=444): px.tag(h, tx((x, y + int(8 * (1 - out_cubic(seg(t, t0, t0 + .2))))), s), s)
def todo(h, t, done, X0=34):
    """되찾을 것 세 가지: done=(기울기, 높이, 자리)가 끝난 시각(None이면 아직)"""
    d = ImageDraw.Draw(h)
    for k, (s, t0) in enumerate(zip(("기울기", "높이", "자리"), done)):
        x = X0 + (0, 76, 152)[k]; ok = t0 is not None and t >= t0; y = 200 - (int(5 * math.sin(math.pi * seg(t, t0, t0 + .3))) if ok else 0); px.tag(h, (x + 15, y), s); d.rectangle([x, y, x + 14, y + 29], fill=(70, 130, 70) if ok else (150, 60, 44), outline=INK); y += 7
        if ok: d.line([(x + 3, y + 8), (x + 6, y + 11), (x + 11, y + 4)], fill=CREAM[2], width=2)
        else: d.line([(x + 4, y + 4), (x + 10, y + 11)], fill=CREAM[2], width=2); d.line([(x + 10, y + 4), (x + 4, y + 11)], fill=CREAM[2], width=2)
def pick(h, t, hot, t0=-1, st=("", ""), ts=0, lb=("난다", "돈다")):
    for k in (0, 1): V.badge(h, (72, 218)[k], 444, "12"[k], t, t0 + .15 * k, 2, st[k] or ("hot" if hot == k else ""), ts, label=lb[k])
def o3(h, t):
    i = fr(t, T3, 46); u = t - T3
    if u < AN: card(h, t, 2, T3 + .85, "넷 다 같은 쪽이면", "몸통은?", L.RED)
    else: card(h, t, 2, T3 + AN, "정답은 2번", "몸통이 거꾸로 돈다", L.RED)
    pick(h, t, -1, -1, ("out", "win"), T3 + AN)
def oA(h, t): card(h, t, 3, .2, "이대로 날리면", "팽이처럼 빙빙!", L.RED); t > .55 and chip(h, t, .55, "그럼 어떻게 멈출까?")
def o4(h, t):
    i = fr(t, T4, 48); u = t - T4
    if u < 1.0: V.step(h, t, T4 + .05, 1, "짝을 바꾸면?")
    else: card(h, t, 4, T4 + 1.0, "2개씩 반대로", "서로 지운다", GOLD[0])
    if 1.05 < u < 2.1: tag(h, at("d", i, t, "m2"), (24, 204), "거꾸로 바뀐 2개")
    if u > 2.5: tag(h, at("d", i, t, "c"), (150, 444), "딱 멈춘 몸통")
def o5(h, t):
    i = fr(t, T5, 38); card(h, t, 5, T5 + .1, "같은 쪽으로 도는 짝", "대각선", GOLD[0])
    if T5 + 1.5 < t < T5 + 2.3: tag(h, at("e", i, t, "c"), (150, 444), "가운데서 만난다")
    if t > T5 + 2.35: chip(h, t, T5 + 2.35, "이제 남은 건 바람")
def o6(h, t):
    i = fr(t, T6, 43); u = t - T6
    if u < 1.0: V.step(h, t, T6 + .05, 2, "바람이 불면?")
    else: card(h, t, 6, T6 + 1.0, "바람이 밀면", "어떻게 버틸까?", L.RED)
    if t > T6 + 1.9: tag(h, at("f", i, t, "hm"), (24, 420), "원래 자리")
    if t > T6 + 1.2: todo(h, t, (None, None, None), 122)
def o7(h, t):
    i = fr(t, T7, 54); card(h, t, 7, T7 + .1, "기울기를 재는", "관성 센서", GOLD[0]); todo(h, t, (T7 + 3.3, None, None))
    if T7 + .5 < t < T7 + 1.6: tag(h, at("g", i, t, "imu"), (34, 444), "깜빡이는 센서")
    if T7 + 1.7 < t < T7 + 3.2: tag(h, at("g", i, t, "lo"), (150, 444), "낮아진 쪽을 더 빨리")
    if t > T7 + 3.3: chip(h, t, T7 + 3.3, "수평! 그런데 아직 너무 높다")
def o8(h, t):
    i = fr(t, T8, 46); card(h, t, 8, T8 + .1, "높이는", "공기의 압력", GOLD[0]); todo(h, t, (0, T8 + 2.85, None))
    if T8 + .4 < t < T8 + 1.7: tag(h, at("h", i, t, "up"), (24, 240), "위는 듬성듬성")
    if T8 + .8 < t < T8 + 2.0: tag(h, at("h", i, t, "dn"), (24, 444), "아래는 빽빽")
    if T8 + 2.05 < t < T8 + 2.85: tag(h, at("h", i, t, "g"), (150, 444), "공기 압력 눈금")
    if t > T8 + 2.9: chip(h, t, T8 + 2.9, "높이도 찾았다. 자리는?")
def o9(h, t):
    i = fr(t, T9, 50); card(h, t, 9, T9 + .1, "자리는", "위성 + 카메라", GOLD[0]); todo(h, t, (0, 0, T9 + 2.6))
    if T9 + .5 < t < T9 + 1.8: tag(h, at("i", i, t, "sat"), (24, 330), "위성 신호")
    if T9 + 1.95 < t < T9 + 2.6: tag(h, at("i", i, t, "pad"), (24, 444), "바닥을 보는 카메라")
    if t > T9 + 2.65 and t < T10 - .05: chip(h, t, T9 + 2.65, "더 신기한 원리는 프로필에")
def o10(h, t):
    i = fr(t, T10, 50); card(h, t, 10, T10 + .1, "드는 힘 = 중력", "그래서 제자리", GOLD[0])
    if T10 + .6 < t < T10 + 2.7: tag(h, at("j", i, t, "up"), (214, 222), "드는 힘")
    if T10 + .9 < t < T10 + 2.7: tag(h, at("j", i, t, "dn"), (214, 430), "중력")
AN = 1.9                                                                                            # 답이 나오는 순간(몸통이 돌기 시작한 뒤)
cam = lambda a, b, z0, z1, x=180, y=340: (lambda t: (x, y, z(t, a, b, z0, z1)))
ep.scenes = [(0, s1, lambda t: (180, 330, 1.10 - .06 * out_cubic(seg(t, 0, .6)) + .9 * in_cubic(seg(t, 1.8, T1B))) if t < T1B else (180, 330, 1.25 - .25 * out_cubic(seg(t, T1B, T1B + .5)) + .04 * seg(t, T1B + .5, T3)), None), (T3, s3, lambda t: (180, 330, 1.02 + .07 * seg(t, T3 + 1, T4)), o3), (T4, s4, lambda t: (180, 330, 1.06 - .05 * seg(t, T4, T4 + 2.1) + .07 * out_cubic(seg(t, T4 + 2.2, T4 + 2.5))), o4), (T5, s5, cam(T5, T6, 1.0, 1.07, 180, 330), o5),
             (T6, s6, lambda t: (170 + 24 * in_out(seg(t, T6 + .5, T6 + 2)), 340, 1.03 + .06 * seg(t, T6, T7)), o6), (T7, s7, cam(T7, T8, 1.0, 1.08, 190, 340), o7), (T8, s8, cam(T8, T9, 1.0, 1.06, 190, 360), o8), (T9, s9, cam(T9, T10, 1.0, 1.05, 180, 340), o9), (T10, s10, lambda t: (180, 335, 1.0 + .04 * seg(t, T10, T10 + 2.6) + .06 * in_out(seg(t, T10 + 2.8, T))), o10)]
ep.shakes = [(.08, 2), (T3 + .55, 2), (T4 + 2.2, 3), (T6 + .4, 3), (T9 + 2.6, 2)]
SFX = [(0, "whoosh_rise"), (.1, "zap"), (.7, "buzz_down"), (1.3, "whoosh_soft"), (1.9, "whoosh_rise"), (T1B + .25, "pop_low"), (T1B + .6, "blip"), (T1B + 1.0, "blip"), (T3, "whoosh_soft"), (T3 + .55, "clank"), (T3 + 1.1, "whoosh_rise"), (T3 + 1.9, "buzz_down"), (T3 + 2.6, "blip"), (T3 + 3.2, "whoosh_soft"),
       (T4, "whoosh_soft"), (T4 + .9, "clank"), (T4 + 1.4, "whoosh_rise"), (T4 + 2.2, "hit_crunch"), (T4 + 2.6, "coin_get"), (T4 + 3.3, "blip_soft"), (T5, "whoosh_soft"), (T5 + .5, "blip"), (T5 + 1.1, "blip"), (T5 + 1.5, "coin_get"), (T5 + 2.35, "whoosh_rise"), (T6, "whoosh_soft"), (T6 + .4, "hit_crunch"), (T6 + 1.2, "alarm_2tone"), (T6 + 1.9, "blip"), (T6 + 2.8, "buzz_down"),
       (T7, "whoosh_soft"), (T7 + .5, "radar_ping"), (T7 + 1.2, "tick"), (T7 + 1.7, "whoosh_rise"), (T7 + 2.5, "tick"), (T7 + 3.3, "coin_get"), (T7 + 3.9, "blip_soft"), (T8, "whoosh_soft"), (T8 + .5, "pop_8bit"), (T8 + 1.3, "buzz_down"), (T8 + 2.1, "tick"), (T8 + 2.85, "coin_get"), (T8 + 3.4, "blip_soft"), (T9, "whoosh_soft"), (T9 + .5, "radar_ping"), (T9 + 1.3, "blip_soft"), (T9 + 1.95, "lock_beep"), (T9 + 2.6, "coin_get"), (T9 + 3.6, "blip_soft"),
       (T10, "whoosh_soft"), (T10 + .5, "pop_low"), (T10 + 1.0, "jingle_up"), (T10 + 2.0, "blip_soft"), (T10 + 2.8, "whoosh_rise"), (T10 + 3.5, "zap")]
# ---------------- 참여형: 첫 장면·시각 맞추기·마지막 ----------------
TE = T10 + 2.55; T3A = T3 + .85
SEG = [(3.6, 6.6, T3A, T4), (6.6, 8.5, .12, 1.72), (8.5, 12.4, T4, T5), (12.4, 15.3, T5, T6), (15.3, 18.7, T6, T7), (18.7, 22.7, T7, T8), (22.7, 26.2, T8, T9), (26.2, 29.8, T9, T10), (29.8, 32.3, T10, TE)]; NZ = SEG[-1][1]      # (새 시작, 새 끝, 옛 시작, 옛 끝)
def NEW(q): n0, n1, o0, o1 = next(g for g in SEG if g[2] <= q < g[3]); return n0 + (q - o0) * (n1 - n0) / (o1 - o0)
def o0(h, t): V.ask(h, t, -1, "날개 넷이 다 같이", "한쪽으로 돌면?"); V.timer(h, t, .7, 3.5); pick(h, t, V.turn(t, .7, 2, .33))
def sQ(t):
    """첫 장면: 둘이 철컥 뒤집혀 넷이 같은 쪽이 되는 순간까지만. 답(도는 몸통)은 아직 안 보인다"""
    k = int(t * 12 + 1e-6); i = k if k < 10 else 10 + (k - 10) % 3; im, a = lay("c", i, t)
    if .55 < t < .95:
        for m_ in ("m1", "m2"): im = L.streaks(im, *a[m_], -90, 360, 16, 44, 62, 5, (K[5], CREAM[2]))
    return air(wind(im, t, .3), t, False)
def sZ(t):
    """바람 속에서 버티는 드론(밀려나는 장면을 오가며)"""
    u = t - NZ; i = int(round(12 + 11 * math.sin(u * 1.5))); im, a = lay("f", i, t); return air(wind(im, t, .7 + .5 * math.sin(u * 1.5) ** 2, 18), t)
def oZ(h, t): V.ask(h, t, NZ + .05, "바람 세게 부는 날", "내 드론이라면?"); pick(h, t, V.turn(t, NZ + 1.1, 2, .45), NZ + .35, lb=("띄운다", "참는다"))
SC = ep.scenes; R_ = [SC[1], (0, s1, SC[0][2], oA)] + SC[2:]
ep.scenes = [(0, sQ, lambda t: (180, 330, 1.16 - .14 * out_cubic(seg(t, 0, .6)) + .05 * math.exp(-max(0, t - .55) * 9) * (t >= .55) + .06 * seg(t, .9, 3.6)), o0)] + [V.pace(ep, q, *g) for q, g in zip(R_, SEG)] + [(NZ, sZ, lambda t: (180, 340, 1.0 + .05 * seg(t, NZ, T - .6) + .05 * in_out(seg(t, T - .6, T))), oZ)]
OS = ep.shakes; ep.shakes = [(.55, 3)] + [(NEW(q), k) for q, k in OS if T3A <= q < TE] + [(NEW(T3 + AN), 2)]
OLD = sorted(SFX); SFX = [(0, "whoosh_rise"), (.55, "clank"), (.6, "zap")] + V.think(.7, 3.5) + sum([V.pacefx(OLD, *g) for g in SEG], []) + V.win(NEW(T3 + AN)) + V.out(NEW(T3 + AN))
SFX += [(NEW(q + .05), "pop_low") for q in (T4, T6)] + [(NZ, "whoosh_rise"), (NZ + .4, "pop_8bit"), (NZ + .55, "pop_8bit")] + [(NZ + 1.1 + .45 * k, "blip_soft") for k in range(9)] + [(NZ + 2.1, "whoosh_soft"), (NZ + 3.6, "whoosh_soft"), (T - .7, "zap")]; SFX.sort()
def _fr(t):
    out = ep.frame(t); return px.dissolve(out, ep.frame(0), seg(t, T - .25, T)) if t > T - .25 else out

frame = V.cover(_fr, lambda h, t: pick(h, 9, -1))

# ---------------- 점검 도구(그대로 둔다) ----------------
def _look(t):
    try: return px.safe_view(frame(t)).resize((W, H), 0)
    except Exception as e: return f"{t}초: {type(e).__name__} {str(e)[:160]}"
def _lab(k):
    r = []; bl = Image.new("RGB", (W, H), (90, 90, 90))
    for i in range(k, int(T * 30), 4):
        try: px.overlay(bl.copy(), i / 30, ep.sc(i / 30)[3])
        except Exception as e: r.append(f"{i / 30:.2f}초 {str(e)[:120]}")
    return r
def _sheet(R, f, c=6):
    [print(r) for r in R if isinstance(r, str)]; R = [r for r in R if not isinstance(r, str)]; os.makedirs(f"out/{ID}", exist_ok=True)
    if R: s = Image.new("RGB", (366 * min(c, len(R)), 646 * -(-len(R) // c))); [s.paste(r, (i % c * 366, i // c * 646)) for i, r in enumerate(R)]; s.save(f"out/{ID}/{f}"); print(f"out/{ID}/{f}")
def _video(ts):
    import subprocess as sp
    v = f"out/{ID}/{ID}.mp4"; go = lambda *a: ["ffmpeg", "-loglevel", "error", *a, "-vf", "scale=360:640:flags=neighbor", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]; n = W * H * 3
    _sheet([Image.frombytes("RGB", (W, H), sp.run(go("-ss", str(t), "-i", v, "-frames:v", "1"), capture_output=True).stdout) for t in ts], "video.png"); p = sp.Popen(go("-i", v), stdout=sp.PIPE); B, F, k = [], [], 0
    while len(b := p.stdout.read(n)) == n:
        B = (B + [np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.int16)])[-3:]; k += 1
        if len(B) == 3: F.append((float(((np.abs(B[1] - B[0]).max(-1) > 40) & (np.abs(B[2] - B[0]).max(-1) < 12)).mean() * 100), round((k - 2) / 30, 2)))
        if min(B[-1][:, 0].max(), B[-1][:, -1].max(), B[-1][0].max(), B[-1][-1].max()) < 14: print("화면 끝이 검다:", round((k - 1) / 30, 2), "초")
    print("깜빡임 % 큰 순서(4 넘으면 그 순간을 연속 프레임으로 볼 것):", [(round(a, 1), t) for a, t in sorted(F, reverse=True)[:6]])
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor as Pool
    a = sys.argv; ts = [float(x) for x in a[2:]]
    if "--look" in a:
        with Pool(3) as p: _sheet(list(p.map(_look, ts)), "look.png")
    elif "--labels" in a:
        with Pool(4) as p: R = sum(p.map(_lab, range(4)), [])
        print(f"글자 문제 {len(R)}곳", *R[:12], sep="\n")
    elif "--video" in a: _video(ts)
    else: px.render_video(frame, T, f"out/{ID}", ID, SFX, (), bgm=BGM, only=ts if "--preview" in a else None); print("done", ID)
