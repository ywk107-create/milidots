"""MD129 무기 이름 퀴즈(비교·랭킹, 픽셀 v3, 33초 참여형, 맑은 낮 톤). 3D = mil/assets_px_names.py → px3/MD129. 장비는 공개 사진 기준 개략, 표식·글자 없음.
흐름(그림은 옛 36.5초판 시각 그대로 그리고 V.pace가 새 시각·순서에 맞춘다): 문제 1 천무의 '무'는 1 춤 2 우거지다(로켓이 느리게) → 2번, 연기가 숲이 된다 → 검은 표범과 K2 → 문제 2 현궁의 '현'은 1 햇살 2 검다 → 1번, 화살이 햇살을 두른다 → 천궁·신궁 → K9 천둥 → 공모함이 터진다 → 문제 3 수리온의 '온'은 1 따뜻함 2 백(100) → 독수리와 100이 부딪쳐 헬기(프로필 칩) → 몇 개 맞혔나요?(첫 장면)"""
import math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone; px_tone.day()
from px_kit3 import *
import px_vote as V, px_ppl as PP, px_names_mat as NMT; NMT.setup()
px.SAFE = True
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 33.0; BGM = "recon"
ep = Ep(ID, T, D, colors=56); A = ep.anc
T2, T3, T4, T5, T6, T7, T8, T9 = 4.0, 8.0, 12.5, 16.5, 20.5, 24.5, 28.0, 32.5; F = 15; TM = T4 + 1.7
@lru_cache(None)
def have(n, i):
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))
fr = lambda t, t0, n, fps=F: max(0, min(n - 1, int((t - t0) * fps + 1e-6)))
ease_ = lambda q: q * q * (3 - 2 * q)
@lru_cache(8)
def base(hz, dr): return L.sky(max(60, hz + 4), 5, drift=dr).copy()
def ground(n, i, t, wind=6):
    q = K0(n, i); a = A(q); hz = int(max(20, min(600, a["hz"][1]))) if "hz" in a else 330; im = base(hz, int(t * wind)).copy(); s = PP.seq(D, q, None, hz); im.paste(s, (0, 0), s); return im, a
def air(im, t, n=20, wind=-16): return L.dust(im, t, n, 5, 200, 600, wind, (CREAM[1], CREAM[2], K[5]))
DUST = ((168, 132, 92), (214, 180, 132), (248, 226, 180)); PUFF = ((150, 160, 168), (204, 210, 208), (244, 242, 230)); STORM = ((34, 40, 62), (58, 68, 96), (96, 108, 138), (156, 168, 188)); px_tone.KEEP.update(PUFF + DUST + STORM)
def glow(im, x, y, t, r=60, n=14, k=1.0):
    """금빛 살: 천천히 도는 빛줄기 + 반짝이"""
    d = ImageDraw.Draw(im)
    for q in range(n):
        a = q * 2 * math.pi / n + t * .7; r0, r1 = r * .52, r * (.80 + .22 * math.sin(q * 2.4 + t * 7)) * k; d.line([x + math.cos(a) * r0, y + math.sin(a) * r0, x + math.cos(a) * r1, y + math.sin(a) * r1], fill=(K[5], CREAM[2], GOLD[1])[q % 3], width=2 if q % 2 else 1)
    return im
def ring(im, x, y, r, c, w=2, sq=.45):
    d = ImageDraw.Draw(im)
    if r > 3: d.ellipse([x - r, y - r * sq, x + r, y + r * sq], outline=c, width=w)
    return im

# ---------------- 장면 그림 ----------------
def s1(t):
    i = fr(t, 0, 60); im, a = ground("a", i, t); dx, dy = a["door"]
    if .20 < t < .75: u = t - .20; im = L.streaks(im, dx, dy, -90, 180, 40, 60 + 330 * u, 110 + 560 * u, 5, (CREAM[2], K[5]))
    if t > 2.25: g = a["gold"]; im = glow(im, g[0], g[1], t, 58, 14, min(1, (t - 2.25) * 2)); s = PP.seq(D, K0("a", i), None, int(max(20, a["hz"][1]))); w = (int(g[0]) - 34, int(g[1]) - 26, int(g[0]) + 34, int(g[1]) + 26); q = s.crop(w); im.paste(q, w[:2], q)
    return air(im, t, 20, -30)
def s2(t):
    u = t - T2; i = fr(t, T2, 60); im, a = ground("b", i, t)
    return air(im, t, 26, -14)
def s3(t):
    u = t - T3; i = fr(t, T3, 68); im, a = ground("c", i, t, 14); mz = a["mz"]
    for q in range(11):
        v = u - (.12 + .20 * q)
        if 0 < v < .16: im = fire(im, [(mz[0], mz[1], 15 - 60 * v), (mz[0] - 6, mz[1] - 8, 11 - 40 * v)], q)
        p = a[f"r{q}"]
        if 0 < v < .62 and -20 < p[0] < 380 and p[1] < 600: im = L.streaks(im, p[0], p[1], 90, 50, 5, 6, 20, int(t * 15) + q, (K[5], GOLD[1]))
    k = 1 - seg(u, 2.4, 3.2); im = L.smoke(im, [(mz[0] + 24 + 9 * j, mz[1] + 92 + 3 * math.sin(j * 2 + t * 5), (13 - 1.4 * abs(j - 3)) * k) for j in range(7)], 4, DUST, .9, 12, t) if k > .1 and u > .1 else im
    return air(im, t, 24, -30)
@lru_cache(4)
def rays(ph, k):
    """해에서 뻗는 넓은 햇살(점무늬 부채)"""
    X, Y = XS - 338, YS - 214; a = np.degrees(np.arctan2(Y, X)) + ph; r = np.hypot(X, Y); m = (np.abs(a % 20 - 10) < 4.2); v = np.clip(1.15 - r / 520, 0, 1); return m & (v * .75 * k > BT)
def s4(t):
    u = t - T4
    if t < TM:
        im, a = ground("d", fr(t, T4, 26), t)
        if u > 1.13: v = u - 1.13; im = L.streaks(im, *a["grip"], -26, 26, 16, 20 + 300 * v, 60 + 560 * v, 5, (CREAM[2], K[5]))
        return air(im, t, 24, 20)
    v = t - TM; i = fr(t, TM, 34); im = base(700, int(420 * v)).copy(); k = seg(v, .35, 1.0); im = L.put(im, (255, 240, 176), rays(int(t * 8) % 20, round(k * 6) / 6)) if k > 0 else im; d = ImageDraw.Draw(im); a = A(K0("m", i)); R_ = 26 + 14 * k + 2 * math.sin(t * 9); [d.ellipse([338 - q, 214 - q, 338 + q, 214 + q], fill=c) for q, c in ((R_ + 7, GOLD[1]), (R_, K[5]), (R_ * .7, CREAM[2]))]
    n, tl = a["nose"], a["tail"]; dx, dy = n[0] - tl[0], n[1] - tl[1]; ln = math.hypot(dx, dy) or 1; dx, dy = dx / ln, dy / ln
    if v > .92: im = L.smoke(im, [(tl[0] - dx * (34 + 15 * j), tl[1] - dy * (34 + 15 * j) + 2 * math.sin(j * 2 + t * 9), 8 + 2.0 * j) for j in range(9)], 5, PUFF, 1.0, 12, t); im = fire(im, [(tl[0] - dx * (4 + 6 * j), tl[1] - dy * (4 + 6 * j), 11 - 1.2 * j) for j in range(7)], int(t * 15))
    s = PP.seq(D, K0("m", i), None, None); im.paste(s, (0, 0), s); im = L.streaks(im, n[0] - 40, n[1] + 30, 160, 34, 14, 70, 300, int(t * 15), (CREAM[2], px_tone.CLOUD[1]))
    if .86 < v < 1.25: q = v - .86; im = L.streaks(im, *a["c"], -90, 180, 44, 30 + 420 * q, 70 + 620 * q, 6, (CREAM[2], K[5], GOLD[1]))
    return im
def s5(t):
    u = t - T5; im, a = ground("s", fr(t, T5, 60), t)
    for q, t0 in ((0, .12), (1, 1.88)):
        v = u - t0
        if 0 < v < .45: im = L.streaks(im, *a[f"b{q}"], -90, 180, 26, 30 + 190 * v, 56 + 330 * v, 5 + q, (CREAM[2], K[5]))
        w = u - 3.28 - .1 * q
        if 0 < w < .5: im = L.streaks(im, a[f"b{q}"][0], a[f"b{q}"][1], -90, 9, 12, 20 + 420 * w, 60 + 700 * w, 7 + q, (CREAM[2], K[5]))
    return air(im, t, 26, 18)
@lru_cache(2)
def storm(): return L.cloud_strip(17, 60, 12, 34, STORM, 40, 720, 190)
def bolt(im, x, y, y1, seed):
    rn = random.Random(seed); P_ = [(x, y)]
    while P_[-1][1] < y1: P_.append((P_[-1][0] + rn.uniform(-15, 13), P_[-1][1] + rn.uniform(12, 24)))
    d = ImageDraw.Draw(im); d.line(P_, fill=GOLD[1], width=5); d.line(P_, fill=K[5], width=3); d.line(P_, fill=CREAM[2], width=1); k = len(P_) // 2; x2, y2 = P_[k]; Q_ = [(x2, y2), (x2 + 14, y2 + 15), (x2 + 19, y2 + 32)]; d.line(Q_, fill=K[5], width=2); return im
def s6(t):
    u = t - T6; i = fr(t, T6, 60); q = K0("f", i); a = A(q); hz = int(max(20, min(600, a["hz"][1]))); im = base(hz, int(t * 5)).copy(); c = np.array(im); s = storm(); dx = int(t * 26); off = int(-200 * (1 - out_cubic(seg(u, 0, .8)))); s = np.take(s[::-1], (np.arange(W) + dx) % s.shape[1], 1); y0 = max(0, -off - 30); s = s[y0:]; top = max(0, off - 30 + 0) if off - 30 > 0 else 0; h_ = min(len(s), H - top); m = s[:h_, :, 3] > 0; c[top:top + h_][m] = s[:h_, :, :3][m]; im = Image.fromarray(c); mz = a["mz"]; v = u - 1.0
    for t0, x, sd in ((1.02, 70, 4), (1.75, 225, 9), (2.9, 120, 14)):
        if 0 <= u - t0 < .20 and int((u - t0) * 30) != 3: im = bolt(im, x, 150, hz + 26, sd)
    s = PP.seq(D, q, None, hz); im.paste(s, (0, 0), s); m2, tu = a["mz2"], a["tur"]; ex, ey = m2[0] - mz[0], m2[1] - mz[1]; ln = math.hypot(ex, ey) or 1; ex, ey = ex / ln, ey / ln
    if 0 <= v < .30: k = 1 - v / .34; im = fire(im, [(mz[0] + ex * (6 + 10 * j), mz[1] + ey * (6 + 10 * j), (24 - 2.6 * j) * k + 3) for j in range(5)] + [(mz[0] + 12 * s_, mz[1] + 8 * s_, 15 * k) for s_ in (-1, 1)], int(t * 30)); im = L.streaks(im, mz[0], mz[1], math.degrees(math.atan2(ey, ex)), 60, 26, 20 + 260 * v, 60 + 460 * v, 5, (CREAM[2], K[5]))
    if .24 < v < 2.2: k = 1 - seg(v, 1.1, 2.2); im = L.smoke(im, [(mz[0] + ex * 12 * j - 26 * v + 5 * math.sin(j * 2), mz[1] + ey * 12 * j - 12 * v, (11 + 9 * min(1, v * 2) - 1.2 * j) * k) for j in range(6)], 6, PUFF, .95, 13, t) if k > .1 else im
    if 0 < v < 1.4: g = a["gr"]; k = 1 - seg(v, .5, 1.4); im = L.smoke(im, [(g[0] + s_ * (30 + 150 * out_cubic(min(1, v))) + 13 * j * s_, g[1] + 4 * math.sin(j * 2), (12 - 1.6 * j) * k) for s_ in (1,) for j in range(4)], 8, DUST, .85, 12, t) if k > .1 else im
    if v > 0:
        for j in range(3):                                                                          # 산으로 번져 가는 소리 고리
            r = (v - .22 * j) * 150
            if 8 < r < 330: im = ring(im, mz[0], mz[1], r, (CREAM[2], K[5], CREAM[2])[j], 2 if r < 200 else 1, .9)
    return air(im, t, 24, -40)
def s7(t):
    u = t - T7; i = fr(t, T7, 52); q = K0("g", i); im, a = ground("g", i, t); return L.streaks(air(im, t, 24, 40), 180, 640, -90, 50, int(4 + 10 * seg(u, 1.8, 2.8)), 120, 560, int(t * 14), (CREAM[2], px_tone.CLOUD[1]))
def s8(t):
    u = t - T8; i = fr(t, T8, 68); q = K0("h", i); im = base(150, int(t * 14)).copy(); s = PP.seq(D, q, None, None); im.paste(s, (0, 0), s); a = A(q); p = a["ps"]
    if 2.28 < u < 2.95: v = u - 2.28; im = L.streaks(im, *p, -90, 180, 46, 20 + 330 * v, 70 + 560 * v, 5, (CREAM[2], K[5], GOLD[1]))
    if 2.30 < u < 2.60: k = 1 - (u - 2.30) / .34; im = glow(im, p[0], p[1], t, 130 * k + 30, 18)
    return L.streaks(im, 420, 330, 180, 45, 7, 60, 420, int(t * 14), (CREAM[2], px_tone.CLOUD[1]))
def s9(t):
    u = t - T9; im, a = ground("i", fr(t, T9, 60), t); x, y = a["pile"]
    if .3 < u < 3.0: d = ImageDraw.Draw(im); [d.arc([x - r, y - 58 * j - r * .30 + 40, x + r, y - 58 * j + r * .30 + 40], (t * 520 + 100 * j) % 360, (t * 520 + 100 * j) % 360 + 95, fill=(CREAM[2], px_tone.CLOUD[1], K[5])[j], width=2) for j, r in enumerate((132, 112, 92))]
    if 3.36 < u < 3.7: v = u - 3.36; im = L.streaks(im, *a["door"], -90, 180, 24, 70 + 200 * v, 100 + 330 * v, 5, (CREAM[2], K[5]))
    return air(im, t, 30, 60)

# ---------------- 글자(고정층) ----------------
def card(h, t, no, t0, small, large, c=INK, t1=None):
    """t1 = 뜻(큰 글자)이 뜨는 때. 그 전에는 물음표"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 192 + k], None); px.text(d, (190, 113 + k), small, INK, FB22, "mt"); k2 = 0 if t1 is None else pop(t, t1) // 2; on = t1 is None or t >= t1; px.text(d, (180, 140 + k + (k2 if on else 0)), large if on else "?", c if on else L.RED, FB22, "mt"); V.sub(h, 180, 168 + k, f"{small} {large}" if on else small)
_tag = tag
def tag(h, p, q, s): _tag(h, p, (q[0], min(q[1], 444)), s)                                       # 영어 줄이 붙어도 자막에 가리지 않게
def score(h, t, k): V.gauge(h, 284, 226, f"SCORE {k}/3", None, "", k / 3, t, -9, 92, 12, 2)
def quiz(h, t, n, t0, ans, q, ops, win, xs=(70, 214)):
    """n번째 문제(새 시각 t): 질문 카드 + 시간 칸 + 번호표. ans에 정답"""
    if t < ans: V.ask(h, t, t0, *q); V.timer(h, t, max(t0, 0) + .5, ans)
    hot = V.turn(t, max(t0, 0) + .5, 2, .42 - .05 * n) if t < ans else -1; score(h, t, n - 1 if t < ans else n)
    for i, s_ in enumerate(ops): V.badge(h, xs[i], 446, str(i + 1), t, t0 + .08 * i, 2, ("win" if i == win else "out") if t >= ans else "hot" if hot == i else "", ans, label=s_)
now = lambda t: t + ep._off                                                                         # 글자층은 옛 시각으로 불린다 → 새 시각
at = lambda n, i, t, k: ep.at(t, *A(K0(n, i))[k])
def chip(h, t, t0, s, x=22, y=444): px.tag(h, (x, y + int(8 * (1 - out_cubic(seg(t, t0, t0 + .2))))), s)
N2, N3, N4, N4B, N5, N6, N7, N8, N9, N10 = 3.2, 6.2, 9.2, 11.7, 14.0, 17.0, 20.0, 22.6, 25.2, 28.8; A3 = N9 + 1.5 * 3.6 / 4.5
def o1(h, t): card(h, t, 6, .1, "6천 건 넘는 공모작", "뽑힌 이름은?", L.RED); score(h, now(t), 2)
def o2(h, t):
    u = t - T2; i = fr(t, T2, 60); card(h, t, 2, T2 + .1, "K2 전차의 별명", "흑표 = 검은 표범", INK, T2 + 1.3)
    if u > 2.5: tag(h, at("b", i, t, "tank"), (206, 206), "K2 전차")
def o3(h, t):
    w = now(t); i = fr(t, T3, 68)
    if w < N2 + 1.1: quiz(h, w, 1, -1, N2, ("천무의 '무'는", "무슨 뜻?"), ("춤", "우거지다"), 1, (56, 187))
    if w >= N2: card(h, w, 1, N2, "2번, 우거질 무", "하늘을 뒤덮는다", L.RED)
    if w >= N2 + 1.2: score(h, w, 1)
def o4(h, t):
    w = now(t)
    if w < N4B + 1.0: quiz(h, w, 2, N4 + .05, N4B, ("현궁의 '현'은", "무슨 뜻?"), ("햇살", "검다"), 0)
    if w >= N4B: card(h, w, 3, N4B, "1번, 햇살 현", "빛과 같은 화살", GOLD[0])
def o5(h, t):
    u = t - T5; i = fr(t, T5, 60); card(h, t, 4, T5 + .1, "천궁 · 신궁", "하늘의 활" if u < 1.95 else "새로운 활", L.RED if u < 1.95 else GOLD[0], T5 + .8 if u < 1.95 else T5 + 1.95)
    if u > .6: tag(h, at("s", i, t, "b0"), (22, 206), "천궁")
    if u > 1.95: tag(h, at("s", i, t, "b1"), (252, 206), "신궁")
    if u > 2.35: chip(h, t, T5 + 2.35, "K9의 별명은 무슨 소리?")
def o6(h, t): u = t - T6; card(h, t, 5, T6 + .1, "K9 자주포의 별명", "천둥", L.RED, T6 + 1.12)
Q3_ = (("마지막, 수리온의", "'온'은 무슨 뜻?"), ("따뜻함", "100"), 1, (66, 206))
def o7(h, t): quiz(h, now(t), 3, N8 + .05, A3, *Q3_)
def o8(h, t):
    u = t - T8; i = fr(t, T8, 68); w = now(t)
    if w < A3: quiz(h, w, 3, N8 + .05, A3, *Q3_)
    elif w < A3 + .8: V.badge(h, 66, 446, "2", w, N8, 2, "win", A3, label="100"); score(h, w, 3)      # 날아드는 100을 가리지 않게 맞은 표만
    if w >= A3: card(h, t, 7, T8 + 1.5, "2번, 독수리 + 100", "수리온!", L.RED, T8 + 2.4)
    if u > 2.9: chip(h, t, T8 + 2.9, "더 많은 장비 이야기는 프로필에")
def o9(h, t):
    w = now(t); V.ask(h, w, N10 + .05, "무기 이름 퀴즈", "몇 개 맞혔나요?"); hot = V.turn(w, N10 + .7, 4, .36)
    for k in range(4): V.badge(h, 50 + 62 * k, 444, str(k), w, N10 + .25 + .12 * k, 2, "hot" if hot == k else "")
ep.scenes = [(0, s1, lambda t: (180, 370, z(t, 0, 1.2, 1.10, 1.0) + .05 * seg(t, 1.4, T2)), o1), (T2, s2, lambda t: (165, 345, z(t, T2, T2 + .7, 1.22, 1.16) - .16 * ease_(seg(t, T2 + .6, T2 + 2.2))), o2), (T3, s3, lambda t: (180, 340, z(t, T3, T4, 1.07, 1.0)), o3), (T4, s4, lambda t: (180, 330, z(t, T4, TM, 1.0, 1.06) if t < TM else z(t, TM, T5, 1.05, 1.0)), o4), (T5, s5, lambda t: (180, 370, z(t, T5, T6, 1.0, 1.05)), o5),
             (T6, s6, lambda t: (170, 360, z(t, T6, T6 + 1.0, 1.06, 1.0) + .03 * seg(t, T6 + 1.1, T7)), o6), (T7, s7, lambda t: (180, 380, z(t, T7, T8, 1.0, 1.08)), o7), (T8, s8, lambda t: (190, 300, z(t, T8, T9, 1.0, 1.05)), o8), (T9, s9, lambda t: (180, 370, z(t, T9, 36.5, 1.05, 1.0)), o9)]
_S = ep.scenes; MAP = [(0, N2, T3, T3 + 1.6, 2), (N2, N3, T3 + 1.6, T4, 2), (N3, N4, T2, T3, 1), (N4, N4B, T4, TM, 3), (N4B, N5, TM, T5, 3), (N5, N6, T5, T6, 4), (N6, N7, T6, T7, 5), (N7, N8, 0, T2, 0), (N8, N9, T7, T8, 6), (N9, N10, T8, T9, 7), (N10, T, T9, 36.5, 8)]      # 새 시각 ← 옛 시각, 장면 번호
ep.scenes = [V.pace(ep, _S[m[4]], *m[:4]) for m in MAP]
NEW = lambda q: next(n0 + (q - a) * (n1 - n0) / (b - a) for n0, n1, a, b, _ in MAP if a <= q < b)
ep.shakes = [(.22, 3), (T2 + 3.1, 1), (T3 + .15, 1), (T3 + 1.0, 1), (T4 + 1.15, 2), (TM + .92, 2), (T5 + 1.90, 2), (T6 + 1.0, 3), (T6 + 1.75, 1), (T8 + 2.32, 3), (T9 + 3.38, 2)]
ep.shakes = sorted((NEW(a), k) for a, k in ep.shakes)
SFX = [(0, "whoosh_rise"), (.20, "boom"), (.5, "whoosh_soft"), (.95, "whoosh_soft"), (1.55, "pop_low"), (2.15, "whoosh_rise"), (2.75, "coin_get"), (3.4, "blip_soft"), (T2, "buzz_down"), (T2 + .1, "blip"), (T2 + .5, "blip"), (T2 + .9, "tick"), (T2 + 1.3, "pop_low"), (T2 + 1.9, "launch_roar"), (T2 + 3.1, "clank"), (T3 + .05, "whoosh_soft")]
SFX += [(T3 + .12 + .2 * q, "launch_roar" if q % 4 == 0 else "whoosh_soft") for q in range(11)] + [(T3 + 1.5, "pop_low"), (T3 + 2.5, "pop_8bit"), (T3 + 3.0, "jingle_up"), (T3 + 3.9, "blip_soft"), (T4, "whoosh_soft"), (T4 + .3, "whoosh_rise"), (T4 + 1.13, "clank"), (T4 + 1.2, "whoosh_soft"), (TM, "whoosh_rise"), (TM + .9, "pop_8bit"), (TM + 1.0, "launch_roar"), (TM + 1.7, "tick"), (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .8, "blip"), (T5 + 1.5, "whoosh_soft"), (T5 + 1.9, "clank"), (T5 + 2.05, "coin_get"), (T5 + 2.5, "whoosh_rise"), (T5 + 3.28, "clank"), (T5 + 3.4, "whoosh_soft")]
SFX += [(T6, "buzz_down"), (T6 + .25, "whoosh_rise"), (T6 + 1.0, "boom"), (T6 + 1.12, "launch_roar"), (T6 + 1.75, "boom"), (T6 + 2.4, "whoosh_soft"), (T6 + 2.9, "hit_crunch"), (T6 + 3.5, "whoosh_soft"), (T7, "whoosh_soft"), (T7 + .45, "blip"), (T7 + 1.05, "buzz_down"), (T7 + 1.75, "blip"), (T7 + 2.35, "whoosh_rise"), (T7 + 3.0, "whoosh_soft"), (T8, "whoosh_rise"), (T8 + .6, "blip_soft"), (T8 + 1.05, "tick"), (T8 + 1.15, "tick"), (T8 + 1.25, "tick"), (T8 + 1.5, "coin_get"), (T8 + 2.0, "whoosh_rise"), (T8 + 2.32, "boom"), (T8 + 2.5, "jingle_up"), (T8 + 3.3, "whoosh_soft"), (T8 + 3.9, "blip_soft"), (T9, "launch_roar"), (T9 + .7, "whoosh_rise"), (T9 + 1.4, "whoosh_soft"), (T9 + 2.1, "whoosh_soft"), (T9 + 2.8, "whoosh_soft"), (T9 + 3.38, "clank"), (T9 + 3.7, "tick")]
OLD = SFX; SFX = sum([V.pacefx(OLD, *m[:4]) for m in MAP], []) + [(0, "launch_roar"), (.03, "whoosh_rise")] + sum([V.think(a, b) + V.win(b) for a, b in ((.5, N2), (N4 + .55, N4B), (N8 + .55, A3))], []) + [(N4 + .05, "pop_low"), (N8 + .05, "pop_low"), (N10 + .05, "pop_low")] + [(N10 + .25 + .12 * k, "clank") for k in range(4)] + [(N10 + .7 + .36 * k, "blip_soft") for k in range(9)]
SFX.sort()
def frame(t):
    out = ep.frame(t); return px.dissolve(out, ep.frame(0), seg(t, T - .15, T)) if t > T - .15 else out

frame = V.cover(frame, lambda h, t: [V.badge(h, (56, 187)[i], 446, str(i + 1), k=2, label=("춤", "우거지다")[i]) for i in (0, 1)])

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
