"""MD127 '0600 집합'은 아침일까 저녁일까: 군대 24시 (픽셀 v3, 35.6초 참여형) → out/MD127/MD127.mp4 + contact.png
사용: python mil/px_md127.py [--preview 초 초 …]   (3D 층은 mil/assets_px_room.py·assets_px_clockfun.py(w) → px3/MD127)
흐름: 새벽 생활관 0600(1 아침 2 저녁) → 12시간 문자판은 하루 두 바퀴 → 24시간 문자판 → 1번! 0600·1800 → 네 자리 → 빨라지는 퀴즈 1300 → +12 → 2130 → 옛 군함 → 지구본 Z·I → 2359 다음은? → 카페의 '열여덟 시' 그 사람 → 지금 몇 시? 네 자리로(첫 장면으로 이어짐)
그림 함수는 옛 34초판 시각(B0…I0)으로 그리고 OT(t)가 새 시각(N*)을 옛 시각으로 바꾼다. 사실·출처는 mil/specs/MD127.json. 생활관·군함·지구본은 개략. 글자는 모두 px.overlay 고정층."""
import json, math, os, sys
from functools import lru_cache
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw
import px, px_ppl as PP, px_vote as V
from px import W, H, INK, CREAM, GOLD, FB11, FB22, text, big, sign, tag, leader, chip, seg, in_out, out_cubic, in_cubic, out_back, clamp, overlay
import px_tone; px_tone.day()                                                   # 밝은 톤(사용자 확정 2026-12-25)
L = PP.setup(); K, E, O, S, XS, YS, BT = L.K, L.E, L.O, L.S, L.XS, L.YS, L.BT
px.SAFE = True
FPS, T, OUT, D = 30, 35.6, "out/MD127", "px3/MD127"
B0, C0, D0, D1, D2, E0, F0, G0, G1, H0, I0 = 2.6, 5.4, 8.2, 11.0, 13.8, 16.6, 19.4, 22.2, 25.0, 28.0, 31.0
anc = lru_cache(None)(lambda n: json.load(open(f"{D}/{n}_anchors.json")))
def over(im, s, dx=0, dy=0): im.paste(s, (int(round(dx)), int(round(dy))), s); return im
@lru_cache(64)
def back(hz, drift): im = L.sky(hz, 3, drift=drift, sun=(318, None)); im = L.ridge(im, hz + 6, 74, 5, (K[1], K[2], K[3]), 90); return L.ridge(im, hz + 20, 44, 11, (K[0], K[1], K[2]), 54, 40)
MOTE = (K[4], K[5], CREAM[1])
def motes(im, t, n=34, y0=150, y1=560): return L.dust(im, t, n, 8, y0, y1, -9, MOTE)                 # 빛줄기 속 먼지
def wake(t): i = int(t * 11) % 32; im = back(330, int(t * 5)).copy(); return motes(PP.grade(over(im, PP.seq(D, "wake", i)), PP.DAWN), t)
def scene_a(t): return wake(t)
def scene_i(t): return wake(t - I0 - 3.6 + 32 * 4 / 11)
def di(t): return int(clamp((t - B0) * 11.6, 0, 31)) if t < C0 else 32 + int(clamp((t - C0) * 16.5, 0, 43)) if t < D0 else 75
def scene_b(t): return motes(PP.seq(D, "dial", di(t)).convert("RGB"), t)
def scene_w(t): i = min(47, int(max(0, t - NW) * 15)); return motes(over(back(330, int(t * 5)).copy(), PP.seq(D, "w", i)), t)
def scene_q(t):
    """퀴즈 시계: 질문과 함께 차르륵 넘어간다"""
    a, k = (Q2, 12) if t < NE else (Q3, 24) if t < NF else (NH - .12, 36) if t < A5 else (A5, 48); i = k + int(clamp((t - a) * (18 if k < 36 else 24), 0, 11)); im = PP.seq(D, "flip", i).convert("RGB")
    if t >= NH - .5: im = nightly(im, t)
    return motes(im, t)
def nightly(lit, t): return lampglow(Image.fromarray((255 * (np.asarray(L.night(lit.convert("RGBA")).convert("RGB")) / 255.) ** 1.75).astype(np.uint8)), lit, t)
def scene_d(t):
    if D1 <= t < D2: i = 11                                                                    # 1800에 멈춰 있고 카메라만 움직인다
    elif D2 <= t < E0: i = 12 + int(clamp((t - D2 - .1) * 18, 0, 11)) if t < D2 + 1.3 else 24 + int(clamp((t - D2 - 1.3) * 18, 0, 11))
    elif t < D1: i = int(clamp((t - D0 - .9) * 18, 0, 11))
    else: i = 36 + int(clamp((t - H0 + .2) * 18, 0, 11)) if t < H0 + 1.3 else 48 + int(clamp((t - H0 - 1.3) * 18, 0, 11))
    im = PP.seq(D, "flip", i).convert("RGB")
    if t >= H0 - .5: lit = im; im = Image.fromarray((255 * (np.asarray(L.night(im.convert("RGBA")).convert("RGB")) / 255.) ** 1.75).astype(np.uint8)); im = lampglow(im, lit, t)                    # 밝은 톤이 밤을 들어 올리는 만큼 미리 어둡게
    return motes(im, t)
def lampglow(im, lit, t):
    """밤: 책상 등불이 왼쪽 위에서 비춘다"""
    q = np.asarray(lit); a = np.array(im); d = np.hypot((XS - 150) / 1.3, YS - 300) + 5 * math.sin(t * 2.1); m = d / 250 < .62 + (BT - .5) * .22; a[m] = q[m]; return Image.fromarray(a)
def scene_e(t): return motes(PP.seq(D, "dial", 75).convert("RGB"), t)
_oc = L.ocean
def _day_sea(im, hz, *a, **k):
    """낮 바다: 노을색 반짝임을 하얀 물비늘로"""
    q = np.array(_oc(im, hz, *a, **k)); s = q[max(0, int(hz)):]
    for c, n in ((K[3], L.Q[2]), (K[4], L.Q[3]), (K[5], CREAM[1])): s[(s == c).all(-1)] = n
    return Image.fromarray(q)
L.ocean = _day_sea
def scene_f(t):
    i = int(t * 8) % 12; a = anc(f"ship{i:03d}"); hz = int(a["hz"][1]) + 40; wl = a["wl"][1] + 40; s = 26 - (t - F0) * 17; im = back(hz, int(t * 6)).copy()
    for f in ("f0", "f1"): x, y = a[f]; x += s; y += 40; im = L.smoke(im, [(x - 10 * k - 3 * math.sin(t + k), y - 6 - 7 * k - 5 * math.sin(t * .8 + k * 2), 7 + 3.2 * k) for k in range(12)], 6, (K[0], K[1], (92, 90, 98), (136, 136, 142)), .95, 13, t)
    im = L.ocean(im, hz, t, t * 26, 70, 318); im = over(im, PP.seq(D, "ship", i), s, 40); w = (YS > wl - 2 + 5 * (L.fbm((XS + t * 26) / 26, YS / 12, 4, 2) - .5) - (XS - 180) * .02) & (YS > wl - 30)
    sea = np.asarray(L.ocean(back(hz, int(t * 6)).copy(), hz, t, t * 26, 70, 318)); im = L.put(im, sea, w); bx, by = a["bow"]; sx, sy = a["stern"]
    im = L.foam(im, [(sx + s + (bx - sx) * u, wl + (sy - by) * (.5 - u) * .2 + 2, 4 + 5 * abs(u - .5)) for u in np.linspace(0, 1, 16)], t * 1.5, 5, 6); return L.dust(im, t, 26, 9, hz + 20, 620, -40, (S[1], CREAM[1], L.Q[3]))
def gi(t): return int(clamp((t - G0) * 12, 0, 26)) if t < G1 else 26 + int(clamp((t - G1) * 20, 0, 39))
def scene_g(t): return motes(PP.seq(D, "globe", gi(t)).convert("RGB"), t)

# ---------------- 새 시각 ----------------
NB, NC, ND, N1, Q2, NE, Q3, NF, NG, NI, NH, NW, NZ = 3.2, 5.3, 7.5, 10.5, 12.7, 15.3, 17.6, 19.8, 22.0, 24.0, 26.8, 28.9, 32.0
A2, A3, A4, A5 = Q2 + 1.6, Q3 + 1.25, 25.6, NH + 1.0                                        # 답이 나오는 시각(고르는 시간이 점점 짧아진다)
OMAP = [(0, NB, 0, B0), (NB, NC, B0, C0), (NC, ND, C0, D0), (ND, N1, D0, D1), (N1, Q2, D1, D2), (Q2, NE, D2, E0), (NE, Q3, E0, F0), (Q3, NF, D2, E0), (NF, NG, F0, G0), (NG, NI, G0, G1), (NI, A4, G1, 25.5), (A4, NH, 25.5, H0 - .05), (NZ, T, I0, I0 + 3.6)]
def OT(t): return next((a + (t - n0) * (b - a) / (n1 - n0) for n0, n1, a, b in OMAP if n0 <= t < n1), t)
P1 = lambda t, t0, k=.05: k * math.exp(-(t - t0) * 9) if t >= t0 else 0
# ---------------- 카메라 ----------------
def scene_at(t):
    q = OT(t); old = lambda fn: (lambda u: fn(OT(u)))
    if t < NB: return scene_a, 170, 600, 1.09 + .05 * in_out(seg(t, 0, NB)), ov_a
    if t < NC: return old(scene_b), 180, 310, 1.30 - .30 * out_cubic(seg(q, B0, B0 + .8)) + .04 * seg(q, B0 + .8, C0), ov_b
    if t < ND: return old(scene_b), 180, 310, 1.04 + .05 * seg(q, C0, D0), ov_c
    if t < N1: return old(scene_d), 180, 320, 1.16 - .14 * out_cubic(seg(q, D0, D0 + .8)) + .03 * seg(q, D0 + .8, D1) + P1(t, ND + .35), ov_d
    if t < Q2: return old(scene_d), 180 + 8 * math.sin((q - D1) * 1.1), 320, 1.05 + .10 * in_out(seg(q, D1, D2)), ov_d1
    if t < NE: return scene_q, 180, 320, 1.03 + .05 * seg(t, Q2, A2) + P1(t, A2), ov_q2
    if t < Q3: return old(scene_e), 190, 300, 1.05 + .10 * in_out(seg(q, E0, F0)), ov_e
    if t < NF: return scene_q, 180, 320, 1.05 + .06 * seg(t, Q3, A3) + P1(t, A3), ov_q3
    if t < NG: return old(scene_f), 180, 320, 1.0 + .05 * seg(q, F0, G0), ov_f
    if t < NH: x, y = anc(f"globe{gi(q):03d}")["kr"]; u = in_out(seg(q, 25.8, 27.2)); return old(scene_g), 180 + (x - 180) * u * .6, 320 + (y + 40 - 320) * u * .6, 1.0 + .03 * seg(q, G0, G1) + .62 * u, ov_g
    if t < NW: return scene_q, 180, 320, 1.06 + .08 * seg(t, NH, A5) + P1(t, A5, .07), ov_h
    if t < NZ: return scene_w, 180, 330, 1.0 + .05 * seg(t, NW, NZ) + P1(t, NW + .55, .03), ov_w
    return old(scene_i), 170, 600, 1.14 - .05 * in_out(seg(q, I0, I0 + 3.6)), ov_i
def at(t, p): _, cx, cy, z, _ = scene_at(t); x0, y0 = clamp(cx - W / z / 2, 0, W - W / z), clamp(cy - H / z / 2, 0, H - H / z); return (p[0] - x0) * z, (p[1] - y0) * z

# ---------------- 글자(고정층) ----------------
def pop(t, t0, h=26): return max(0, int(round(h * (1 - out_back(seg(t, t0, t0 + .35))))))
def num(t): px._NUM["34,326"] = 1 + sum(t >= q for q in (NC, ND, N1, Q2, NE, Q3, NF, NG, NI, NH))
def card(h, t, t0, a, b, c=INK): num(t); y = pop(t, t0); d = sign(h, [34, 104 + y, 326, 192 + y], None); text(d, (190, 113 + y), a, INK, FB22, "mt"); text(d, (180, 140 + y), b, c, FB22, "mt"); V.sub(h, 180, 168 + y, f"{a} {b}")
def two(h, t, t0, a, l, r):
    """왼쪽 → 오른쪽 두 값. 값 아래에 한글·영어 이름"""
    num(t); y = pop(t, t0); d = sign(h, [34, 104 + y, 326, 200 + y], None); px.head(d, 34, 326, 110 + y, a)
    for x, (s_, n) in ((106, l), (254, r)): big(h, (x, 141 + y), n, GOLD[1], scale=1); d = ImageDraw.Draw(h); text(d, (x, 157 + y), s_, INK, FB11, "mt"); V.sub(h, x, 173 + y, s_)
    d = ImageDraw.Draw(h); d.line([166, 142 + y, 190, 142 + y], fill=INK, width=2); d.polygon([(190, 137 + y), (198, 142 + y), (190, 147 + y)], fill=INK)
def pick(h, t, t0, ans, ops, win, xs=(70, 214), y=446, per=.4):
    """번호표 둘: 고르는 동안 눈길이 오가고 ans에 정답·탈락. ans 전에는 시간 칸이 준다"""
    hot = V.turn(t, t0 + .25, 2, per) if t < ans else -1
    for i, s_ in enumerate(ops): V.badge(h, xs[i], y, str(i + 1), t, t0 + .08 * i, 2, ("win" if i == win else "out") if t >= ans else "hot" if hot == i else "", ans, label=s_)
def speed(h, t, n): V.gauge(h, 284, 226, f"SPEED x{n}", None, "", min(1, n / 4 + .03 * math.sin(t * 20)), t, -9, 86)
MA = ("아침", "저녁")
def ov_a(h, t):
    V.ask(h, t, -1, "'0600 집합!'", "아침? 저녁?"); V.timer(h, t, .9, 3.05); hot = V.turn(t, .9, 2, .42)
    for i in (0, 1): V.badge(h, (66, 232)[i], 352, str(i + 1), t, -1, 2, "hot" if hot == i else "", label=MA[i])
def ov_b(h, t): card(h, t, NB, "그냥 '6시'라고 하면", "하루에 두 번")
def ov_c(h, t): card(h, t, NC + .05, "군대는 하루를", "24시간으로 센다")
def ov_d(h, t):
    a = ND + .35
    if t < ND + 1.45: card(h, t, ND, "1번, 0600은", "아침 6시", L.RED); pick(h, t, ND - 1, a, MA, 0) if t < ND + 1.35 else None
    else: two(h, t, ND + 1.45, "아침 6시와 저녁 6시", ("아침 6시", "0600"), ("저녁 6시", "1800"))
def ov_d1(h, t):
    card(h, t, N1, "쌍점 없이", "네 자리 숫자"); a = anc("flip011"); d = ImageDraw.Draw(h)
    for n, s_, t0 in (("hh", "앞 두 자리 = 시", N1 + .5), ("mm", "뒤 두 자리 = 분", N1 + 1.0)):
        if t > t0: x, y = at(t, a[n]); X = int(x); Y = int(y) - 22; d.line([X - 46, Y + 6, X - 46, Y, X + 46, Y, X + 46, Y + 6], fill=GOLD[1], width=2); tag(h, (int(clamp(X - 52, 18, 180)), Y - 34), s_)
def quiz(h, t, t0, ans, q, ops, win, done, n):
    V.ask(h, t, t0, *q) if t < ans else card(h, t, ans - .2, *done, L.RED); t < ans and V.timer(h, t, t0 + .2, ans); t < ans and speed(h, t, n); pick(h, t, t0, ans, ops, win, per=.4 - .06 * n)
def ov_q2(h, t): quiz(h, t, Q2, A2, ("그럼 이 시각은", "몇 시?"), ("1 PM", "3 PM"), 0, ("1번, 1300은", "오후 1시"), 1)
def ov_e(h, t):
    num(t); q = OT(t); y = pop(t, NE); one = q < 18.1; f = "1시 + 12 = 13시" if one else "9시 + 12 = 21시"; d = sign(h, [34, 104 + y, 326, 192 + y], None); text(d, (190, 113 + y), "오후 시각은", INK, FB22, "mt"); text(d, (180, 140 + y), f, L.RED, FB22, "mt"); V.sub(h, 180, 168 + y, "오후 시각은 " + f)
    a, r = anc("dial075")["c"], 118; g = 12 * out_cubic(seg(q, 17.0, 17.8) if one else seg(q, 18.2, 19.0)); s_ = 1 if one else 9; d = ImageDraw.Draw(h); P = [at(t, (a[0] + r * .52 * math.sin(math.radians(15 * (s_ + k * g / 24))), a[1] - r * .52 * math.cos(math.radians(15 * (s_ + k * g / 24))))) for k in range(25)]
    if g > .3: d.line(P, fill=INK, width=7); d.line(P, fill=GOLD[1], width=4); x, yy = P[-1]; d.ellipse([x - 6, yy - 6, x + 6, yy + 6], fill=L.RED, outline=INK)
def ov_q3(h, t): quiz(h, t, Q3, A3, ("더 빠르게,", "이건 몇 시?"), ("8:30", "9:30"), 1, ("2번, 2130은", "밤 9시 30분"), 2)
def ov_f(h, t): two(h, t, NF, "미군이 쓰기 시작한 해", ("해군", "1920"), ("육군", "1942"))
def ov_g(h, t):
    q = OT(t)
    if t < NI: return card(h, t, NG, "끝에 붙는 글자는", "Z = UTC 기준")
    if t < A4: V.ask(h, t, NI, "그럼 한국 시간은", "무슨 글자?"); V.timer(h, t, NI + .2, A4); speed(h, t, 3)
    else: card(h, t, A4 - .2, "2번, UTC+9는", "글자 I", L.RED)
    if t < A4 + .75: pick(h, t, NI, A4, ("J", "I"), 1, per=.22)
    elif t < NH - .05: tag(h, (22, 444), "군대 말의 이유는 프로필에")
    if t > A4 + .6 and t < NH - .1: x, y = at(t, anc(f"globe{gi(q):03d}")["kr"]); X, Y = int(clamp(x - 90, 20, 200)), int(clamp(y + 60, 215, 380)); leader(ImageDraw.Draw(h), [int(x), int(y), X + 16, Y + 8], GOLD[1]); tag(h, (X, Y), "한국")
def ov_h(h, t): quiz(h, t, NH, A5, ("23:59, 1분 뒤는?", "빨리!"), ("2360", "0000"), 1, ("2번, 자정이 지나면", "다시 0000"), 4)
def ov_w(h, t):
    V.ask(h, t, NW + .05, "'열여덟 시에 보자'", "꼭 이러는 사람 있다")
    if t > NW + 1.35: u = out_back(seg(t, NW + 1.35, NW + 1.6)); px.big(h, (182, 232 - int(8 * u) + int(3 * math.sin(t * 6))), "?", GOLD[2], 2 if t > NW + 1.42 else 3, shadow=INK)
def ov_i(h, t):
    V.ask(h, t, NZ + .05, "지금 몇 시예요?", "네 자리로!"); u = t - NZ
    for k in range(4):                                                                       # 네 칸 숫자가 계속 돈다(답은 댓글)
        if u > .25 + .16 * k: y = 326 + pop(t, NZ + .25 + .16 * k, 20); x = 40 + 52 * k + 10 * (k > 1); d = ImageDraw.Draw(h); d.rectangle([x + 3, y + 3, x + 47, y + 53], fill=INK); px.panel(d, [x, y, x + 44, y + 50], V.RED if int(u * 3) % 4 == k else px.NIGHT, bevel=1); n = (0, 1, 2)[int(t * 4) % 3] if k == 0 else int(t * 7 + k * 3) % (4 if k == 1 else 6 if k == 2 else 10); big(h, (x + 23, y + 26), str(n), CREAM[2], scale=2)

# ---------------- 타임라인 ----------------
CAPS = [(b["t"][0], b["t"][1], b["caption"], b["hl"]) for b in json.load(open(f"{px.ROOT}/mil/specs/MD127.json", encoding="utf-8"))["beats"]]
def clack(t0, k=.13): return [(round(t0 + i * k, 2), "tick") for i in range(4)] + [(round(t0 + 4.2 * k, 2), "clank")]
SFX = [(0.0, "whoosh_rise"), (.3, "lock_beep"), (.6, "lock_beep")] + V.think(.9, 3.05) + [(NB, "whoosh_soft")] + [(round(NB + .2 + i * .18, 2), "tick") for i in range(10)] + [(NC, "pop_low")] + [(round(NC + .2 + i * .18, 2), "tick") for i in range(11)] + [(ND, "whoosh_soft")] + V.win(ND + .35) + clack(ND + .98) + [(ND + 1.5, "coin_get"), (N1, "pop_low"), (N1 + .5, "blip"), (N1 + 1.0, "blip"), (N1 + 1.7, "tick")]
for a_, b_ in ((Q2, A2), (Q3, A3), (NH - .12, A5)): SFX += clack(a_, .13 if a_ < 20 else .09) + V.think(a_ + .6, b_) + V.win(b_)
SFX += clack(A5, .09) + [(NE, "whoosh_soft"), (NE + .1, "pop_low"), (NE + .35, "whoosh_rise"), (NE + 1.0, "clank"), (NE + 1.35, "whoosh_rise"), (NE + 2.0, "clank"), (NF, "whoosh_soft"), (NF + .1, "pop_low"), (NF + .8, "blip"), (NF + 1.5, "blip"), (NG, "whoosh_soft"), (NG + .1, "pop_low"), (NG + .9, "tick"), (NG + 1.5, "tick"), (NI, "whoosh_rise")] + V.think(NI + .3, A4) + V.win(A4) + [(NW, "whoosh_soft"), (NW + .1, "pop_low")] + [(round(NW + .55 + i * .35, 2), "tick") for i in range(4)] + [(NW + 1.35, "pop_8bit"), (NW + 2.2, "buzz_down"), (NZ, "whoosh_soft"), (NZ + .1, "pop_low")] + [(round(NZ + .25 + .16 * k, 2), "clank") for k in range(4)] + [(round(NZ + 1.1 + i * .3, 2), "tick") for i in range(8)]
SFX.sort()
BOUNDS = [(b - .2, b) for b in (NB, ND, Q2, NE, Q3, NF, NG, NH, NW, NZ)]
def frame(t):
    fn, cx, cy, z, ov = scene_at(t); out = px.cam(px.limit(fn(t), 56), cx, cy, z)
    for a, b in BOUNDS:
        if a <= t < b: g, ncx, ncy, nz, _ = scene_at(b + .001); out = px.dissolve(out, px.cam(px.limit(g(b + .001), 56), ncx, ncy, nz), seg(t, a, b))
    out = overlay(out, t, ov); return px.hud(out, t, CAPS)
_fr = frame
def frame(t):
    out = _fr(t); return px.dissolve(out, _fr(0), seg(t, T - .10, T)) if t > T - .10 else out
frame = V.cover(frame, lambda h, t: [V.badge(h, (66, 232)[i], 352, str(i + 1), k=2, label=MA[i]) for i in (0, 1)])

if __name__ == "__main__":
    if "--preview" in sys.argv: px.render_video(frame, T, OUT, "MD127", SFX, (), only=[float(x) for x in sys.argv[sys.argv.index("--preview") + 1:]] or [.8, 4, 7, 10.4, 12.9, 15.9, 18, 20.8, 23.6, 27.4, 29.8, 32.4])
    else: px.render_video(frame, T, OUT, "MD127", SFX, (), bgm="lab"); print("done")
